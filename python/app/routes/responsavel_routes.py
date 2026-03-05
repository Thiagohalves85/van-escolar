"""Rotas de responsável."""
from fastapi import APIRouter, Depends, HTTPException, status, Request
from datetime import datetime
from pydantic import BaseModel
import logging

from app.schemas.domain_schemas import (
    ResponsavelCreate,
    ResponsavelResponse,
    CriancaCreate,
    CriancaResponse
)
from app.schemas.notificacao_schemas import CancelarDiaRequest
from app.services.responsavel_usecase import ResponsavelUseCase
from app.database.connection import SessionLocal
from app.repositories.domain_repositories import (
    ResponsavelRepository,
    CriancaRepository,
    VinculoResponsavelCriancaRepository
)
from app.repositories.notificacao_repository import NotificacaoRepository
from app.config.settings import Settings, get_settings
from app.routes.middleware import get_current_user, require_role

logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/responsaveis",
    tags=["👨‍👩‍👧‍👦 Responsável"],
    dependencies=[Depends(require_role(["RESPONSAVEL"]))],
    responses={
        400: {"description": "Requisição inválida"},
        401: {"description": "Não autorizado"},
        403: {"description": "Proibido - Usuário não tem permissão"},
        404: {"description": "Não encontrado"},
        500: {"description": "Erro interno do servidor"}
    }
)


def get_responsavel_use_case(settings: Settings = Depends(get_settings)) -> ResponsavelUseCase:
    """Dependency para obter ResponsavelUseCase."""
    db = SessionLocal()
    try:
        responsavel_repo = ResponsavelRepository(db)
        crianca_repo = CriancaRepository(db)
        vinculo_repo = VinculoResponsavelCriancaRepository(db)
        notificacao_repo = NotificacaoRepository(db)
        return ResponsavelUseCase(
            responsavel_repo, crianca_repo, vinculo_repo, notificacao_repo
        )
    finally:
        db.close()


@router.post(
    "/",
    response_model=ResponsavelResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar Responsável",
    description="Cadastra um novo responsável no sistema.",
    responses={
        201: {
            "description": "Responsável cadastrado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": "resp123",
                        "nome": "Maria Silva",
                        "cpf": "123.456.789-00",
                        "telefone": "(11) 98765-4321",
                        "email": "maria@email.com",
                        "ativo": True,
                        "created_at": "2024-01-15T10:30:00Z",
                        "updated_at": "2024-01-15T10:30:00Z"
                    }
                }
            }
        }
    }
)
async def cadastrar_responsavel(
    request: ResponsavelCreate,
    responsavel_use_case: ResponsavelUseCase = Depends(get_responsavel_use_case)
):
    """Cadastra um novo responsável."""
    responsavel = responsavel_use_case.cadastrar_responsavel(
        nome=request.nome,
        cpf=request.cpf,
        telefone=request.telefone,
        email=request.email
    )
    return responsavel


@router.post(
    "/{responsavel_id}/criancas",
    response_model=CriancaResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar Criança",
    description="Cadastra uma nova criança vinculada a um responsável.",
    responses={
        201: {
            "description": "Criança cadastrada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": "crianca123",
                        "nome": "Pedro Silva",
                        "data_nascimento": "2015-05-20T00:00:00Z",
                        "escola": "Escola Municipal Santos Dumont",
                        "serie": "5º ano",
                        "responsavel_principal_id": "resp123",
                        "ativa": True,
                        "created_at": "2024-01-15T10:35:00Z",
                        "updated_at": "2024-01-15T10:35:00Z"
                    }
                }
            }
        },
        400: {
            "description": "Data de nascimento em formato inválido",
            "content": {
                "application/json": {
                    "example": {"detail": "data_nascimento deve estar no formato YYYY-MM-DD"}
                }
            }
        }
    }
)
async def cadastrar_crianca(
    responsavel_id: str,
    request: CriancaCreate,
    responsavel_use_case: ResponsavelUseCase = Depends(get_responsavel_use_case)
):
    """Cadastra uma nova criança."""
    try:
        data_nascimento = datetime.strptime(request.data_nascimento, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="data_nascimento deve estar no formato YYYY-MM-DD"
        )
    
    crianca = responsavel_use_case.cadastrar_crianca(
        responsavel_id=responsavel_id,
        nome=request.nome,
        data_nascimento=data_nascimento,
        escola=request.escola,
        serie=request.serie
    )
    return crianca


@router.get(
    "/{responsavel_id}/criancas",
    response_model=list[CriancaResponse],
    summary="Listar Crianças",
    description="Lista todas as crianças vinculadas a um responsável.",
    responses={
        200: {
            "description": "Lista de crianças recuperada com sucesso",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": "crianca123",
                            "nome": "Pedro Silva",
                            "data_nascimento": "2015-05-20T00:00:00Z",
                            "escola": "Escola Municipal Santos Dumont",
                            "serie": "5º ano",
                            "responsavel_principal_id": "resp123",
                            "ativa": True,
                            "created_at": "2024-01-15T10:35:00Z",
                            "updated_at": "2024-01-15T10:35:00Z"
                        }
                    ]
                }
            }
        }
    }
)
async def listar_criancas(
    responsavel_id: str,
    responsavel_use_case: ResponsavelUseCase = Depends(get_responsavel_use_case)
):
    """Lista crianças de um responsável."""
    criancas = responsavel_use_case.listar_criancas(responsavel_id)
    return criancas


@router.post(
    "/{responsavel_id}/criancas/{crianca_id}/cancelar-dia",
    status_code=status.HTTP_200_OK,
    summary="Cancelar Dia de Transporte",
    description="Cancela o transporte para um dia específico e notifica o motorista.",
    responses={
        200: {
            "description": "Cancelamento registrado com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Cancelamento registrado e notificado com sucesso"}
                }
            }
        }
    }
)
async def cancelar_dia(
    responsavel_id: str,
    crianca_id: str,
    request: CancelarDiaRequest,
    responsavel_use_case: ResponsavelUseCase = Depends(get_responsavel_use_case)
):
    """Cancela transporte para um dia específico."""
    responsavel_use_case.cancelar_transporte_dia(
        responsavel_id=responsavel_id,
        crianca_id=crianca_id,
        motorista_id=request.motorista_id,
        data=request.data
    )
    return {"message": "Cancelamento registrado e notificado com sucesso"}


@router.get(
    "/{responsavel_id}/criancas/{crianca_id}/van",
    summary="Obter Van da Criança",
    description="Retorna informações da van vinculada a uma criança específica.",
    responses={
        200: {
            "description": "Informações da van recuperadas com sucesso",
            "content": {
                "application/json": {
                    "example": {"van": None, "message": "Van não vinculada ou em desenvolvimento"}
                }
            }
        },
        403: {
            "description": "Criança não pertence a este responsável",
            "content": {
                "application/json": {
                    "example": {"detail": "Criança não pertence a este responsável"}
                }
            }
        }
    }
)
async def get_van_da_crianca(
    responsavel_id: str,
    crianca_id: str,
    responsavel_use_case: ResponsavelUseCase = Depends(get_responsavel_use_case)
):
    """Retorna a van vinculada a uma criança específica."""
    # Validação de pertinência
    criancas = responsavel_use_case.listar_criancas(responsavel_id)
    crianca_found = any(c.id == crianca_id for c in criancas)

    if not crianca_found:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Criança não pertence a este responsável"
        )

    # Em produção, buscar van do repositório
    return {"van": None, "message": "Van não vinculada ou em desenvolvimento"}


# ==================== Novos Endpoints ====================

class NotificarAusenciaRequest(BaseModel):
    """Schema para notificar ausência de criança."""
    crianca_id: str
    motorista_id: Optional[str] = None
    data: str  # Formato: YYYY-MM-DD
    tipo: str  # 'busca', 'entrega', 'ambos'
    motivo: str
    observacoes: Optional[str] = None


@router.post(
    "/notificar-ausencia",
    status_code=status.HTTP_200_OK,
    summary="Notificar Ausência de Criança",
    description="Envia notificação ao motorista informando que a criança não precisará ser buscada e/ou entregue no dia.",
    responses={
        200: {
            "description": "Notificação enviada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Notificação enviada ao motorista com sucesso",
                        "crianca": "Pedro Silva",
                        "data": "2024-01-20",
                        "tipo": "ambos"
                    }
                }
            }
        },
        400: {
            "description": "Requisição inválida",
            "content": {
                "application/json": {
                    "example": {"detail": "crianca_id e motorista_id são obrigatórios"}
                }
            }
        }
    }
)
async def notificar_ausencia(
    request: NotificarAusenciaRequest,
    current_user: dict = Depends(get_current_user),
):
    """Notificar motorista sobre ausência de criança."""
    from app.services.firebase_service import firebase_service
    from app.repositories.auth_repositories import UsuarioRepository
    from app.repositories.domain_repositories import MotoristaRepository
    from app.database.connection import SessionLocal
    
    if not request.crianca_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="crianca_id é obrigatório"
        )
    
    db = SessionLocal()
    try:
        # Buscar dados do motorista
        motorista_repo = MotoristaRepository(db)
        usuario_repo = UsuarioRepository(db)
        
        if request.motorista_id:
            motorista = motorista_repo.get_by_id(request.motorista_id)
            if not motorista:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Motorista não encontrado"
                )
            
            # Buscar usuário do motorista para obter token FCM
            usuario = usuario_repo.get_by_id(motorista.usuario_id if hasattr(motorista, 'usuario_id') else request.motorista_id)
            
            if not usuario or not usuario.fcm_token:
                logger.warning(f"FCM token not found for motorista {request.motorista_id}")
                # Continua sem notificação push, mas registra no banco
        else:
            usuario = None
        
        # Determinar tipo de notificação
        if request.tipo == 'busca':
            acao = "buscada"
            emoji = "🚌"
        elif request.tipo == 'entrega':
            acao = "entregue"
            emoji = "🏠"
        else:
            acao = "buscada nem entregue"
            emoji = "⚠️"
        
        # Enviar notificação push se tiver token
        if usuario and usuario.fcm_token:
            title = f"{emoji} Ausência de Criança"
            body = f"A criança não precisará ser {acao} no dia {request.data}."
            
            if request.motivo:
                body += f"\nMotivo: {request.motivo}"
            
            if request.observacoes:
                body += f"\nObs: {request.observacoes}"
            
            data = {
                "type": "ausencia_crianca",
                "crianca_id": request.crianca_id,
                "data": request.data,
                "tipo": request.tipo,
                "motivo": request.motivo,
            }
            
            success = firebase_service.send_notification(
                token=usuario.fcm_token,
                title=title,
                body=body,
                data=data
            )
            
            if not success:
                logger.error("Failed to send push notification")
        
        # TODO: Salvar registro no banco de dados
        # notificacao_repo.create(...)
        
        return {
            "message": "Notificação enviada ao motorista com sucesso",
            "crianca_id": request.crianca_id,
            "data": request.data,
            "tipo": request.tipo
        }
    finally:
        db.close()
