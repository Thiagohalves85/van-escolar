"""Rotas de notificações e usuário."""
from fastapi import APIRouter, Depends, HTTPException, status, Request

from app.schemas.notificacao_schemas import NotificacaoResponse
from app.database.connection import SessionLocal
from app.repositories.notificacao_repository import NotificacaoRepository
from app.config.settings import Settings, get_settings
from app.routes.middleware import get_current_user


router = APIRouter(
    tags=["🔔 Notificações"],
    responses={
        400: {"description": "Requisição inválida"},
        401: {"description": "Não autorizado"},
        404: {"description": "Não encontrado"},
        500: {"description": "Erro interno do servidor"}
    }
)


def get_notificacao_repository(settings: Settings = Depends(get_settings)) -> NotificacaoRepository:
    """Dependency para obter NotificacaoRepository."""
    db = SessionLocal()
    try:
        return NotificacaoRepository(db)
    finally:
        db.close()


@router.get(
    "/usuarios/{usuario_id}/notificacoes",
    response_model=list[NotificacaoResponse],
    summary="Listar Notificações do Usuário",
    description="Lista todas as notificações de um usuário (paginado: 50 itens).",
    responses={
        200: {
            "description": "Lista de notificações recuperada com sucesso",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": "notif123",
                            "tipo": "MOTORISTA_CHEGADA",
                            "mensagem": "O motorista está chegando para buscar seu filho",
                            "crianca_id": "crianca123",
                            "responsavel_id": "resp123",
                            "motorista_id": "motorista456",
                            "empresa_id": None,
                            "van_id": "van789",
                            "lida": False,
                            "canal": "APP",
                            "created_at": "2024-01-15T12:00:00Z",
                            "updated_at": "2024-01-15T12:00:00Z"
                        }
                    ]
                }
            }
        }
    }
)
async def listar_notificacoes(
    usuario_id: str,
    current_user: dict = Depends(get_current_user),
    notificacao_repo: NotificacaoRepository = Depends(get_notificacao_repository)
):
    """Lista notificações de um usuário."""
    # Paginação hardcoded (50, 0) como no Go
    notificacoes = notificacao_repo.get_by_usuario(usuario_id, limit=50, offset=0)
    return notificacoes


@router.post(
    "/usuarios/{usuario_id}/notificacoes/{notif_id}/ler",
    status_code=status.HTTP_200_OK,
    summary="Marcar Notificação como Lida",
    description="Marca uma notificação específica como lida.",
    responses={
        200: {
            "description": "Notificação marcada como lida",
            "content": {
                "application/json": {
                    "example": {"message": "Notificação lida"}
                }
            }
        },
        404: {
            "description": "Notificação não encontrada",
            "content": {
                "application/json": {
                    "example": {"detail": "Notificação não encontrada"}
                }
            }
        }
    }
)
async def marcar_como_lida(
    usuario_id: str,
    notif_id: str,
    current_user: dict = Depends(get_current_user),
    notificacao_repo: NotificacaoRepository = Depends(get_notificacao_repository)
):
    """Marca notificação como lida."""
    success = notificacao_repo.mark_as_read(notif_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notificação não encontrada"
        )
    return {"message": "Notificação lida"}
