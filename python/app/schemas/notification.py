"""
Schemas para notificações Firebase
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


class FCMTokenRegister(BaseModel):
    """Schema para registro de token FCM."""
    token: str = Field(..., description="FCM token do dispositivo")


class NotificationCreate(BaseModel):
    """Schema para criar notificação."""
    title: str = Field(..., description="Título da notificação")
    body: str = Field(..., description="Corpo da notificação")
    data: Optional[Dict[str, str]] = Field(default=None, description="Dados adicionais")
    notification_type: Optional[str] = Field(default=None, description="Tipo de notificação")


class NotificationResponse(BaseModel):
    """Schema de resposta de notificação."""
    id: str
    user_id: str
    type: str
    title: str
    body: str
    data: Dict[str, Any]
    read: bool
    created_at: datetime

    class Config:
        from_attributes = True
