"""Rotas de motorista."""
from fastapi import APIRouter, Depends, HTTPException, status, Request, Query
from pydantic import BaseModel
import logging

from app.schemas.domain_schemas import CriancaResponse
from app.schemas.notificacao_schemas import (
    NotificacaoBuscaRequest,
    NotificacaoEntregaRequest,
    NotificacaoImprevistoRequest
)
from app.services.motorista_usecase import MotoristaUseCase
from app.services.notification_service import NotificationService
from app.database.connection import SessionLocal
from app.repositories.domain_repositories import (
    MotoristaRepository,
    CriancaRepository
)
from app.repositories.notificacao_repository import NotificacaoRepository
from app.config.settings import Settings, get_settings
from app.routes.middleware import require_role, get_current_user

logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/motoristas",
    tags=["🚐 Motorista"],
    dependencies=[Depends(require_role(["MOTORISTA"]))],
    responses={
        400: {"description": "Requisição inválida"},
        401: {"description": "Não autorizado"},
        403: {"description": "Proibido - Usuário não tem permissão"},
        404: {"description": "Não encontrado"},
        500: {"description": "Erro interno do servidor"}
    }
)


class NotificarProximaCriancaRequest(BaseModel):
    """Schema para notificar próxima criança."""
    crianca_id: str
    responsavel_id: str
    tipo: str  # 'busca' ou 'entrega'


def get_motorista_use_case(settings: Settings = Depends(get_settings)) -> MotoristaUseCase:
    """Dependency para obter MotoristaUseCase."""
    db = SessionLocal()
    try:
        motorista_repo = MotoristaRepository(db)
        crianca_repo = CriancaRepository(db)
        notificacao_repo = NotificacaoRepository(db)
        return MotoristaUseCase(
            motorista_repo, crianca_repo, notificacao_repo
        )
    finally:
        db.close()


@router.get(
    "/{motorista_id}/van/criancas",
    response_model=list[CriancaResponse],
    summary="Listar Crianças da Van",
    description="Lista todas as crianças vinculadas a uma van do motorista.",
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
async def listar_criancas_da_van(
    motorista_id: str,
    van_id: str = Query(..., description="ID da van é obrigatório na query string"),
    motorista_use_case: MotoristaUseCase = Depends(get_motorista_use_case)
):
    """Lista crianças da van."""
    criancas = motorista_use_case.listar_criancas_da_van(motorista_id, van_id)
    return criancas


@router.post(
    "/{motorista_id}/notificacoes/busca",
    status_code=status.HTTP_200_OK,
    summary="Notificar Busca",
    description="Envia notificação informando que a van está indo buscar a criança.",
    responses={
        200: {
            "description": "Notificação enviada com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Notificação de busca enviada com sucesso"}
                }
            }
        }
    }
)
async def notificar_busca(
    motorista_id: str,
    request: NotificacaoBuscaRequest,
    motorista_use_case: MotoristaUseCase = Depends(get_motorista_use_case)
):
    """Notifica que van está indo buscar a criança."""
    motorista_use_case.notificar_busca(
        motorista_id=motorista_id,
        crianca_id=request.crianca_id,
        responsavel_id=request.responsavel_id
    )
    return {"message": "Notificação de busca enviada com sucesso"}


@router.post(
    "/{motorista_id}/notificacoes/entrega",
    status_code=status.HTTP_200_OK,
    summary="Notificar Entrega",
    description="Envia notificação informando que a criança foi entregue ao responsável.",
    responses={
        200: {
            "description": "Notificação enviada com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Notificação de entrega enviada com sucesso"}
                }
            }
        }
    }
)
async def notificar_entrega(
    motorista_id: str,
    request: NotificacaoEntregaRequest,
    motorista_use_case: MotoristaUseCase = Depends(get_motorista_use_case)
):
    """Notifica que criança foi entregue."""
    motorista_use_case.notificar_entrega(
        motorista_id=motorista_id,
        crianca_id=request.crianca_id,
        responsavel_id=request.responsavel_id
    )
    return {"message": "Notificação de entrega enviada com sucesso"}


@router.post(
    "/{motorista_id}/notificacoes/imprevisto",
    status_code=status.HTTP_200_OK,
    summary="Notificar Imprevisto",
    description="Envia notificação de imprevisto de rota (atraso, cancelamento, etc).",
    responses={
        200: {
            "description": "Notificação enviada com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Notificação de imprevisto enviada com sucesso"}
                }
            }
        }
    }
)
async def notificar_imprevisto(
    motorista_id: str,
    request: NotificacaoImprevistoRequest,
    motorista_use_case: MotoristaUseCase = Depends(get_motorista_use_case)
):
    """Notifica imprevisto de rota."""
    motorista_use_case.informar_imprevisto(
        motorista_id=motorista_id,
        responsavel_id=request.responsavel_id,
        mensagem=request.mensagem
    )
    return {"message": "Notificação de imprevisto enviada com sucesso"}


@router.post(
    "/notificar-proxima-crianca",
    status_code=status.HTTP_200_OK,
    summary="Notificar Próxima Criança",
    description="Envia notificação para o responsável informando que a criança será a próxima a ser buscada ou entregue.",
    responses={
        200: {
            "description": "Notificação enviada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Notificação enviada com sucesso",
                        "crianca": "Pedro Silva",
                        "acao": "busca"
                    }
                }
            }
        },
        400: {
            "description": "Requisição inválida",
            "content": {
                "application/json": {
                    "example": {"detail": "crianca_id e responsavel_id são obrigatórios"}
                }
            }
        }
    }
)
async def notificar_proxima_crianca(
    request: NotificarProximaCriancaRequest,
    current_user: dict = Depends(get_current_user),
):
    """Notificar responsável que criança será a próxima."""
    from app.services.firebase_service import firebase_service
    from app.repositories.auth_repositories import UsuarioRepository
    from app.database.connection import SessionLocal
    
    if not request.crianca_id or not request.responsavel_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="crianca_id e responsavel_id são obrigatórios"
        )
    
    # Buscar token FCM do responsável
    db = SessionLocal()
    try:
        usuario_repo = UsuarioRepository(db)
        responsavel = usuario_repo.get_by_id(request.responsavel_id)
        
        if not responsavel or not responsavel.fcm_token:
            logger.warning(f"FCM token not found for user {request.responsavel_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Responsável não encontrado ou sem token FCM"
            )
        
        # Determinar tipo de notificação
        acao = "buscada" if request.tipo == "busca" else "entregue"
        emoji = "🚌" if request.tipo == "busca" else "🏠"
        
        # Enviar notificação push
        title = f"{emoji} Próxima Parada"
        body = f"A criança será a próxima a ser {acao}. Favor aguardar no local!"
        
        data = {
            "type": "proxima_crianca",
            "crianca_id": request.crianca_id,
            "acao": request.tipo,
        }
        
        success = firebase_service.send_notification(
            token=responsavel.fcm_token,
            title=title,
            body=body,
            data=data
        )
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Erro ao enviar notificação"
            )
        
        return {
            "message": "Notificação enviada com sucesso",
            "crianca_id": request.crianca_id,
            "acao": request.tipo
        }
    finally:
        db.close()
