"""Rotas de empresa."""
from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.domain_schemas import (
    VanCreate,
    VanResponse,
    VanMotoristaVinculo,
    VanCriancaVinculo
)
from app.services.empresa_usecase import EmpresaUseCase
from app.database.connection import SessionLocal
from app.repositories.domain_repositories import (
    EmpresaRepository,
    VanRepository,
    VinculoVanCriancaRepository
)
from app.repositories.notificacao_repository import NotificacaoRepository
from app.config.settings import Settings, get_settings
from app.routes.middleware import require_role


router = APIRouter(
    prefix="/empresas",
    tags=["🏢 Empresa"],
    dependencies=[Depends(require_role(["EMPRESA"]))],
    responses={
        400: {"description": "Requisição inválida"},
        401: {"description": "Não autorizado"},
        403: {"description": "Proibido - Usuário não tem permissão"},
        404: {"description": "Não encontrado"},
        500: {"description": "Erro interno do servidor"}
    }
)


def get_empresa_use_case(settings: Settings = Depends(get_settings)) -> EmpresaUseCase:
    """Dependency para obter EmpresaUseCase."""
    db = SessionLocal()
    try:
        empresa_repo = EmpresaRepository(db)
        van_repo = VanRepository(db)
        vinculo_repo = VinculoVanCriancaRepository(db)
        notificacao_repo = NotificacaoRepository(db)
        return EmpresaUseCase(
            empresa_repo, van_repo, vinculo_repo, notificacao_repo
        )
    finally:
        db.close()


@router.post(
    "/{empresa_id}/vans",
    response_model=VanResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar Van",
    description="Cadastra uma nova van para a empresa.",
    responses={
        201: {
            "description": "Van cadastrada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": "van789",
                        "placa": "ABC-1234",
                        "modelo": "Mercedes-Benz Sprinter",
                        "cor": "Branco",
                        "capacidade": 20,
                        "empresa_id": "empresa123",
                        "motorista_id": None,
                        "ativa": True,
                        "created_at": "2024-01-15T11:00:00Z",
                        "updated_at": "2024-01-15T11:00:00Z"
                    }
                }
            }
        }
    }
)
async def cadastrar_van(
    empresa_id: str,
    request: VanCreate,
    empresa_use_case: EmpresaUseCase = Depends(get_empresa_use_case)
):
    """Cadastra uma nova van."""
    van = empresa_use_case.cadastrar_van(
        empresa_id=empresa_id,
        placa=request.placa,
        modelo=request.modelo,
        cor=request.cor,
        capacidade=request.capacidade
    )
    return van


@router.post(
    "/{empresa_id}/vans/{van_id}/motorista",
    status_code=status.HTTP_200_OK,
    summary="Vincular Motorista à Van",
    description="Vincula um motorista a uma van específica.",
    responses={
        200: {
            "description": "Motorista vinculado com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Motorista vinculado à Van com sucesso"}
                }
            }
        }
    }
)
async def vincular_motorista(
    empresa_id: str,
    van_id: str,
    request: VanMotoristaVinculo,
    empresa_use_case: EmpresaUseCase = Depends(get_empresa_use_case)
):
    """Vincula motorista à van."""
    empresa_use_case.vincular_motorista_a_van(
        empresa_id=empresa_id,
        van_id=van_id,
        motorista_id=request.motorista_id
    )
    return {"message": "Motorista vinculado à Van com sucesso"}


@router.post(
    "/{empresa_id}/vans/{van_id}/criancas",
    status_code=status.HTTP_201_CREATED,
    summary="Vincular Criança à Van",
    description="Vincula uma criança a uma van específica.",
    responses={
        201: {
            "description": "Criança vinculada com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Criança vinculada à Van com sucesso"}
                }
            }
        }
    }
)
async def vincular_crianca(
    empresa_id: str,
    van_id: str,
    request: VanCriancaVinculo,
    empresa_use_case: EmpresaUseCase = Depends(get_empresa_use_case)
):
    """Vincula criança à van."""
    empresa_use_case.vincular_crianca_a_van(
        empresa_id=empresa_id,
        van_id=van_id,
        crianca_id=request.crianca_id
    )
    return {"message": "Criança vinculada à Van com sucesso"}


@router.get(
    "/{empresa_id}/vans",
    response_model=list[VanResponse],
    summary="Listar Vans da Empresa",
    description="Lista todas as vans de uma empresa.",
    responses={
        200: {
            "description": "Lista de vans recuperada com sucesso",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": "van789",
                            "placa": "ABC-1234",
                            "modelo": "Mercedes-Benz Sprinter",
                            "cor": "Branco",
                            "capacidade": 20,
                            "empresa_id": "empresa123",
                            "motorista_id": "motorista456",
                            "ativa": True,
                            "created_at": "2024-01-15T11:00:00Z",
                            "updated_at": "2024-01-15T11:00:00Z"
                        }
                    ]
                }
            }
        }
    }
)
async def listar_vans(
    empresa_id: str,
    empresa_use_case: EmpresaUseCase = Depends(get_empresa_use_case)
):
    """Lista vans da empresa."""
    vans = empresa_use_case.listar_vans(empresa_id)
    return vans


@router.get(
    "/{empresa_id}/criancas/sem-van",
    summary="Listar Crianças sem Van",
    description="Lista crianças que ainda não estão vinculadas a nenhuma van.",
    responses={
        200: {
            "description": "Lista de crianças sem van",
            "content": {
                "application/json": {
                    "example": []
                }
            }
        }
    }
)
async def listar_criancas_sem_van(
    empresa_id: str,
    empresa_use_case: EmpresaUseCase = Depends(get_empresa_use_case)
):
    """Lista crianças não vinculadas a nenhuma van."""
    # Em produção, buscar do repositório de crianças
    return []
