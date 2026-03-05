"""
Firebase Service - Configuração e envio de notificações FCM
"""
import json
import logging
from typing import Optional, List, Dict, Any
from pathlib import Path

import firebase_admin
from firebase_admin import credentials, messaging, exceptions

logger = logging.getLogger(__name__)


class FirebaseService:
    """Serviço para gerenciamento de notificações Firebase."""
    
    _instance: Optional['FirebaseService'] = None
    _initialized: bool = False
    
    def __new__(cls) -> 'FirebaseService':
        """Singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Inicializar Firebase Admin SDK."""
        if FirebaseService._initialized:
            return
        
        try:
            # Caminho para o service account JSON
            service_account_path = Path(__file__).parent.parent.parent / 'firebase-service-account.json'
            
            if not service_account_path.exists():
                logger.warning(f"Firebase service account not found at {service_account_path}")
                logger.warning("Push notifications will not work")
                return
            
            # Inicializar Firebase Admin
            cred = credentials.Certificate(str(service_account_path))
            firebase_admin.initialize_app(cred)
            
            FirebaseService._initialized = True
            logger.info("Firebase Admin SDK initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing Firebase: {e}")
    
    def send_notification(
        self,
        token: str,
        title: str,
        body: str,
        data: Optional[Dict[str, str]] = None,
        notification_type: Optional[str] = None
    ) -> bool:
        """
        Enviar notificação push para um token FCM.
        
        Args:
            token: FCM token do dispositivo
            title: Título da notificação
            body: Corpo da notificação
            data: Dados adicionais (payload)
            notification_type: Tipo de notificação para categorização
        
        Returns:
            bool: True se enviado com sucesso
        """
        if not FirebaseService._initialized:
            logger.error("Firebase not initialized")
            return False
        
        try:
            # Preparar mensagem
            message = messaging.Message(
                notification=messaging.Notification(
                    title=title,
                    body=body,
                ),
                data=data or {},
                token=token,
                android=messaging.AndroidConfig(
                    priority='high',
                    notification=messaging.AndroidNotification(
                        sound='default',
                        color='#4CAF50',
                    )
                ),
                apns=messaging.APNSConfig(
                    payload=messaging.APNSPayload(
                        aps=messaging.Aps(
                            sound='default',
                            badge=1,
                        )
                    )
                ),
            )
            
            # Enviar
            response = messaging.send(message)
            logger.info(f"Successfully sent notification: {response}")
            return True
            
        except exceptions.FirebaseError as e:
            logger.error(f"Firebase error sending notification: {e}")
            return False
        except Exception as e:
            logger.error(f"Error sending notification: {e}")
            return False
    
    def send_multicast(
        self,
        tokens: List[str],
        title: str,
        body: str,
        data: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Enviar notificação para múltiplos tokens.
        
        Args:
            tokens: Lista de FCM tokens
            title: Título da notificação
            body: Corpo da notificação
            data: Dados adicionais
        
        Returns:
            Dict com resultados do envio
        """
        if not FirebaseService._initialized:
            return {"success": 0, "failure": len(tokens)}
        
        try:
            message = messaging.MulticastMessage(
                notification=messaging.Notification(
                    title=title,
                    body=body,
                ),
                data=data or {},
                tokens=tokens,
                android=messaging.AndroidConfig(
                    priority='high',
                    notification=messaging.AndroidNotification(
                        sound='default',
                        color='#4CAF50',
                    )
                ),
            )
            
            response = messaging.send_multicast(message)
            
            return {
                "success": response.success_count,
                "failure": response.failure_count,
                "total": len(tokens)
            }
            
        except Exception as e:
            logger.error(f"Error sending multicast notification: {e}")
            return {"success": 0, "failure": len(tokens)}
    
    def subscribe_to_topic(self, token: str, topic: str) -> bool:
        """Inscrever token em um tópico."""
        if not FirebaseService._initialized:
            return False
        
        try:
            response = messaging.subscribe_to_topic([token], topic)
            return response.success_count > 0
        except Exception as e:
            logger.error(f"Error subscribing to topic: {e}")
            return False
    
    def unsubscribe_from_topic(self, token: str, topic: str) -> bool:
        """Cancelar inscrição em um tópico."""
        if not FirebaseService._initialized:
            return False
        
        try:
            response = messaging.unsubscribe_from_topic([token], topic)
            return response.success_count > 0
        except Exception as e:
            logger.error(f"Error unsubscribing from topic: {e}")
            return False


# Singleton instance
firebase_service = FirebaseService()