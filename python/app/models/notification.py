"""
Modelo de Notificações
"""
from enum import Enum
from datetime import datetime
from typing import Optional, Dict, Any


class NotificationType(str, Enum):
    """Tipos de notificação."""
    MOTORISTA_CHEGADA = "motorista_chegada"
    NOVA_VIAGEM = "nova_viagem"
    PAGAMENTO = "pagamento"
    LEMBRETE = "lembrete"
    ALERTA = "alerta"
    MENSAGEM = "mensagem"


class Notification:
    """Modelo de notificação."""
    
    def __init__(
        self,
        id: str,
        user_id: str,
        type: NotificationType,
        title: str,
        body: str,
        data: Optional[Dict[str, Any]] = None,
        read: bool = False,
        created_at: Optional[datetime] = None
    ):
        self.id = id
        self.user_id = user_id
        self.type = type
        self.title = title
        self.body = body
        self.data = data or {}
        self.read = read
        self.created_at = created_at or datetime.utcnow()
    
    def to_dict(self) -> Dict[str, Any]:
        """Converter para dicionário."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "type": self.type.value,
            "title": self.title,
            "body": self.body,
            "data": self.data,
            "read": self.read,
            "created_at": self.created_at.isoformat()
        }