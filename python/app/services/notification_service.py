"""
Notification Service - Lógica de negócio para notificações
"""
import logging
from typing import List, Optional, Dict
from datetime import datetime

from app.services.firebase_service import firebase_service
from app.models.notification import Notification, NotificationType
from app.repositories.auth_repositories import UsuarioRepository
from app.database.connection import SessionLocal

logger = logging.getLogger(__name__)


class NotificationService:
    """Serviço para gerenciamento de notificações da aplicação."""

    def __init__(self):
        self.db = SessionLocal()
        self.usuario_repo = UsuarioRepository(self.db)
    
    async def notify_motorista_chegada(
        self,
        responsavel_id: str,
        responsavel_name: str,
        local: str = "Escola"
    ) -> bool:
        """
        Notificar responsável que motorista chegou.
        
        Args:
            responsavel_id: ID do responsável
            responsavel_name: Nome do responsável
            local: Local de chegada
        
        Returns:
            bool: Sucesso do envio
        """
        # Pegar token FCM do responsável
        responsavel = await self.usuario_repo.get_by_id(responsavel_id)
        if not responsavel or not responsavel.fcm_token:
            logger.warning(f"FCM token not found for user {responsavel_id}")
            return False
        
        # Criar notificação
        title = "🚌 Motorista Chegou!"
        body = f"O motorista chegou para {local.lower()}"
        
        data = {
            "type": "motorista_chegada",
            "local": local,
            "timestamp": datetime.utcnow().isoformat(),
        }
        
        # Enviar notificação
        success = firebase_service.send_notification(
            token=responsavel.fcm_token,
            title=title,
            body=body,
            data=data
        )
        
        # Salvar no histórico
        if success:
            await self._save_notification(
                user_id=responsavel_id,
                type=NotificationType.MOTORISTA_CHEGADA,
                title=title,
                body=body,
                data=data
            )
        
        return success
    
    async def notify_empresa_nova_viagem(
        self,
        empresa_id: str,
        motorista_name: str,
        responsaveis_count: int
    ) -> bool:
        """Notificar empresa sobre nova viagem criada."""
        empresa = await self.usuario_repo.get_by_id(empresa_id)
        if not empresa or not empresa.fcm_token:
            return False
        
        title = "🆕 Nova Viagem Criada"
        body = f"Motorista {motorista_name} com {responsaveis_count} passageiros"
        
        data = {
            "type": "nova_viagem",
            "motorista": motorista_name,
            "passageiros": str(responsaveis_count),
        }
        
        success = firebase_service.send_notification(
            token=empresa.fcm_token,
            title=title,
            body=body,
            data=data
        )
        
        if success:
            await self._save_notification(
                user_id=empresa_id,
                type=NotificationType.NOVA_VIAGEM,
                title=title,
                body=body,
                data=data
            )
        
        return success
    
    async def notify_responsavel_pagamento(
        self,
        responsavel_id: str,
        valor: float,
        status: str = "confirmado"
    ) -> bool:
        """Notificar responsável sobre pagamento."""
        responsavel = await self.usuario_repo.get_by_id(responsavel_id)
        if not responsavel or not responsavel.fcm_token:
            return False
        
        emoji = "✅" if status == "confirmado" else "⚠️"
        title = f"{emoji} Pagamento {status.capitalize()}"
        body = f"Valor: R$ {valor:.2f}"
        
        data = {
            "type": "pagamento",
            "valor": str(valor),
            "status": status,
        }
        
        success = firebase_service.send_notification(
            token=responsavel.fcm_token,
            title=title,
            body=body,
            data=data
        )
        
        if success:
            await self._save_notification(
                user_id=responsavel_id,
                type=NotificationType.PAGAMENTO,
                title=title,
                body=body,
                data=data
            )
        
        return success
    
    async def notify_topic(
        self,
        topic: str,
        title: str,
        body: str,
        data: Optional[Dict[str, str]] = None
    ) -> Dict[str, int]:
        """
        Enviar notificação para um tópico.
        
        Args:
            topic: Nome do tópico (ex: 'empresas', 'motoristas', 'responsaveis')
            title: Título da notificação
            body: Corpo da notificação
            data: Dados adicionais
        
        Returns:
            Dict com contagem de sucesso/falha
        """
        if not firebase_service._initialized:
            return {"success": 0, "failure": 0}
        
        try:
            message = messaging.Message(
                notification=messaging.Notification(
                    title=title,
                    body=body,
                ),
                data=data or {},
                topic=topic,
                android=messaging.AndroidConfig(
                    priority='high',
                    notification=messaging.AndroidNotification(
                        sound='default',
                        color='#4CAF50',
                    )
                ),
            )
            
            response = messaging.send(message)
            logger.info(f"Sent to topic {topic}: {response}")
            return {"success": 1, "failure": 0}
            
        except Exception as e:
            logger.error(f"Error sending to topic: {e}")
            return {"success": 0, "failure": 1}
    
    async def _save_notification(
        self,
        user_id: str,
        type: NotificationType,
        title: str,
        body: str,
        data: Dict
    ):
        """Salvar notificação no banco de dados."""
        # Implementar persistência no banco
        pass


# Singleton
notification_service = NotificationService()