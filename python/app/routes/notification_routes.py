"""
Rotas para gerenciamento de notificações
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.schemas.notification import (
    NotificationCreate,
    NotificationResponse,
    FCMTokenRegister
)
from app.services.notification_service import notification_service
from app.services.firebase_service import firebase_service
from app.routes.middleware import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/notificacoes",
    tags=["🔔 Notificações Firebase"],
    responses={
        400: {"description": "Requisição inválida"},
        401: {"description": "Não autorizado"},
        404: {"description": "Não encontrado"},
        500: {"description": "Erro interno do servidor"}
    }
)


@router.post(
    "/register-fcm-token",
    status_code=status.HTTP_201_CREATED,
    summary="Registrar Token FCM",
    description="Registra o token FCM do dispositivo do usuário para receber notificações push.",
    responses={
        201: {
            "description": "Token registrado com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "FCM token registered successfully"}
                }
            }
        }
    }
)
async def register_fcm_token(
    token_data: FCMTokenRegister,
    current_user = Depends(get_current_user)
):
    """Registrar token FCM do usuário."""
    from app.database.connection import SessionLocal
    from app.repositories.auth_repositories import UsuarioRepository
    
    usuario_id = current_user['usuario_id']
    
    # Salvar token no banco de dados
    db = SessionLocal()
    try:
        repo = UsuarioRepository(db)
        success = repo.update_fcm_token(usuario_id, token_data.token)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to register FCM token"
            )
        
        logger.info(f"FCM token registered for user {usuario_id}")
        return {"message": "FCM token registered successfully"}
    finally:
        db.close()


@router.get(
    "/",
    response_model=List[NotificationResponse],
    summary="Obter Notificações (Paginado)",
    description="Obtém as notificações do usuário autenticado com paginação.",
    responses={
        200: {
            "description": "Lista de notificações recuperada com sucesso",
            "content": {
                "application/json": {
                    "example": []
                }
            }
        }
    }
)
async def get_notifications(
    skip: int = 0,
    limit: int = 20,
    current_user = Depends(get_current_user)
):
    """Obter notificações do usuário."""
    # Implementar no notification_repository
    return []


@router.post(
    "/send-test",
    summary="Enviar Notificação de Teste",
    description="Envia uma notificação de teste para um token FCM específico.",
    responses={
        200: {
            "description": "Notificação de teste enviada com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Test notification sent"}
                }
            }
        },
        500: {
            "description": "Erro ao enviar notificação",
            "content": {
                "application/json": {
                    "example": {"detail": "Failed to send notification"}
                }
            }
        }
    }
)
async def send_test_notification(
    token: str,
    current_user = Depends(get_current_user)
):
    """Enviar notificação de teste."""
    success = firebase_service.send_notification(
        token=token,
        title="🧪 Notificação de Teste",
        body="Esta é uma notificação de teste do Firebase",
        data={"type": "test"}
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to send notification"
        )
    
    return {"message": "Test notification sent"}