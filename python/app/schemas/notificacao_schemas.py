"""Schemas de notificação."""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

from app.models.enums import TipoNotificacao, CanalNotificacao


class NotificacaoCreate(BaseModel):
    """Schema para criar notificação."""
    tipo: TipoNotificacao
    mensagem: str
    crianca_id: Optional[str] = None
    responsavel_id: Optional[str] = None
    motorista_id: Optional[str] = None
    empresa_id: Optional[str] = None
    van_id: Optional[str] = None
    canal: CanalNotificacao = CanalNotificacao.APP


class NotificacaoResponse(BaseModel):
    """Schema de resposta de notificação."""
    id: str
    tipo: TipoNotificacao
    mensagem: str
    crianca_id: Optional[str]
    responsavel_id: Optional[str]
    motorista_id: Optional[str]
    empresa_id: Optional[str]
    van_id: Optional[str]
    lida: bool
    canal: CanalNotificacao
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class NotificacaoBuscaRequest(BaseModel):
    """Schema para notificação de busca."""
    crianca_id: str
    responsavel_id: str


class NotificacaoEntregaRequest(BaseModel):
    """Schema para notificação de entrega."""
    crianca_id: str
    responsavel_id: str


class NotificacaoImprevistoRequest(BaseModel):
    """Schema para notificação de imprevisto."""
    responsavel_id: str
    mensagem: str


class CancelarDiaRequest(BaseModel):
    """Schema para cancelar dia de transporte."""
    data: str = Field(..., description="Formato: YYYY-MM-DD")
    motorista_id: str
