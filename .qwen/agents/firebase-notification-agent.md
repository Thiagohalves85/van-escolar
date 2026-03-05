# 🤖 Agente de Configuração Firebase - Van Escolar Notifications

## 📋 Visão Geral

Agente especializado em configuração e implementação do Firebase Cloud Messaging (FCM) para envio de notificações push entre os usuários da aplicação Van Escolar (Empresa, Motorista e Responsável).

---

## 🎯 Objetivo

Configurar infraestrutura completa de notificações push usando Firebase para:
- **Notificações Empresa → Motorista:** Nova viagem, alteração de rota
- **Notificações Empresa → Responsável:** Confirmação de pagamento, avisos gerais
- **Notificações Motorista → Responsável:** Chegada para busca, chegada para entrega
- **Notificações Sistema → Todos:** Lembretes, alertas de segurança

---

## 🏗️ Arquitetura de Notificações

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    Firebase Cloud Messaging (FCM)                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────┐         ┌──────────────┐         ┌──────────────┐    │
│  │   Empresa    │         │  Motorista   │         │  Responsável │    │
│  │   (Web/App)  │         │    (App)     │         │    (App)     │    │
│  └──────┬───────┘         └──────┬───────┘         └──────┬───────┘    │
│         │                       │                       │             │
│         │  FCM Token            │  FCM Token            │ FCM Token   │
│         │  Register             │  Register             │ Register    │
│         ▼                       ▼                       ▼             │
│  ┌─────────────────────────────────────────────────────────────────┐  │
│  │                    Firebase Cloud Messaging                     │  │
│  │                         (FCM Service)                           │  │
│  └────────────────────────────┬────────────────────────────────────┘  │
│                               │                                       │
│                               ▼                                       │
│  ┌─────────────────────────────────────────────────────────────────┐  │
│  │              Backend API Python (FastAPI + Firebase Admin)      │  │
│  │                                                                 │  │
│  │  ┌──────────────────────────────────────────────────────────┐  │  │
│  │  │  Notification Service                                    │  │  │
│  │  │  - Gerencia tokens FCM por usuário                       │  │  │
│  │  │  - Envia notificações via Firebase Admin SDK             │  │  │
│  │  │  - Templates por tipo de notificação                     │  │  │
│  │  │  - Histórico de notificações                             │  │  │
│  │  └──────────────────────────────────────────────────────────┘  │  │
│  └─────────────────────────────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
van-escolar/
├── python/
│   ├── app/
│   │   ├── services/
│   │   │   ├── firebase_service.py          # Firebase Admin SDK
│   │   │   └── notification_service.py      # Lógica de notificações
│   │   ├── routes/
│   │   │   └── notification_routes.py       # Endpoints de notificação
│   │   ├── models/
│   │   │   └── notification.py              # Model de notificações
│   │   └── schemas/
│   │       └── notification.py              # Pydantic schemas
│   ├── requirements.txt                      # firebase-admin adicionado
│   └── firebase-service-account.json         # Service Account (não versionar)
│
├── mobile/van_escolar/
│   ├── android/
│   │   ├── app/
│   │   │   ├── google-services.json         # Firebase config Android
│   │   │   └── src/main/
│   │   │       ├── kotlin/.../
│   │   │       │   └── MainActivity.kt      # Config FCM
│   │   │       └── AndroidManifest.xml      # Permissões
│   │   └── build.gradle.kts
│   ├── lib/
│   │   ├── core/
│   │   │   └── firebase/
│   │   │       ├── firebase_config.dart     # Inicialização Firebase
│   │   │       └── fcm_service.dart         # FCM client
│   │   ├── services/
│   │   │   └── notification_service.dart    # Notificações locais
│   │   └── presentation/
│   │       └── widgets/
│   │           └── notification_handler.dart
│   └── pubspec.yaml                          # firebase_messaging
│
└── .qwen/
    └── agents/
        └── firebase-notification-agent.md    # Este arquivo
```

---

## 🚀 Passo a Passo de Configuração

### Fase 1: Configurar Projeto Firebase

#### 1.1. Acessar Firebase Console
```
1. Acesse: https://console.firebase.google.com/
2. Clique em "Add project" ou selecione projeto existente
3. Projeto atual: van-escolar-46ed7
   - Project ID: van-escolar-46ed7
   - Project Number: 689723033139
```

#### 1.2. Habilitar Cloud Messaging
```
1. No Console Firebase → Project Overview
2. Menu lateral → Cloud Messaging
3. Status deve estar: Enabled
```

#### 1.3. Gerar Service Account (Backend)
```
1. Console Firebase → Project Settings (⚙️)
2. Aba: Service accounts
3. Clique em: Generate new private key
4. Salve o JSON como: firebase-service-account.json
5. ⚠️ GUARDE EM LOCAL SEGURO - Não versionar no Git!
```

#### 1.4. Configurar App Android
```
1. Console Firebase → Project Settings → Your apps
2. Se não existir, clique em: Add app → Android
3. Package name: com.vanescolar.app
   (deve bater com applicationId no build.gradle.kts)
4. Download google-services.json
5. Coloque em: mobile/van_escolar/android/app/google-services.json
```

---

### Fase 2: Configurar Backend Python

#### 2.1. Adicionar Firebase Admin SDK
```bash
cd python

# Editar requirements.txt
# Adicionar linha:
firebase-admin>=6.4.0

# Instalar
pip install -r requirements.txt
```

#### 2.2. Criar Service de Firebase
Criar arquivo: `python/app/services/firebase_service.py`

```python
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
```

#### 2.3. Criar Service de Notificações
Criar arquivo: `python/app/services/notification_service.py`

```python
"""
Notification Service - Lógica de negócio para notificações
"""
import logging
from typing import List, Optional, Dict
from datetime import datetime

from app.services.firebase_service import firebase_service
from app.models.notification import Notification, NotificationType
from app.repositories.usuario_repository import UsuarioRepository

logger = logging.getLogger(__name__)


class NotificationService:
    """Serviço para gerenciamento de notificações da aplicação."""
    
    def __init__(self):
        self.usuario_repo = UsuarioRepository()
    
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
```

#### 2.4. Criar Model de Notificação
Criar arquivo: `python/app/models/notification.py`

```python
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
```

#### 2.5. Criar Rotas de Notificação
Criar arquivo: `python/app/routes/notification_routes.py`

```python
"""
Rotas para gerenciamento de notificações
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.schemas.notification import (
    NotificationCreate,
    NotificationResponse,
    FCMTokenRegister
)
from app.services.notification_service import notification_service
from app.services.firebase_service import firebase_service
from app.dependencies import get_current_user

router = APIRouter(prefix="/api/notificacoes", tags=["Notificações"])


@router.post("/register-fcm-token", status_code=status.HTTP_201_CREATED)
async def register_fcm_token(
    token_data: FCMTokenRegister,
    current_user = Depends(get_current_user)
):
    """Registrar token FCM do usuário."""
    # Salvar token no banco de dados do usuário
    # Implementar no usuario_repository
    from app.repositories.usuario_repository import UsuarioRepository
    repo = UsuarioRepository()
    await repo.update_fcm_token(current_user.id, token_data.token)
    
    return {"message": "FCM token registered successfully"}


@router.get("/", response_model=List[NotificationResponse])
async def get_notifications(
    skip: int = 0,
    limit: int = 20,
    current_user = Depends(get_current_user)
):
    """Obter notificações do usuário."""
    # Implementar no notification_repository
    return []


@router.post("/send-test")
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
```

#### 2.6. Atualizar requirements.txt
```txt
# Adicionar no final do arquivo python/requirements.txt

# Firebase
firebase-admin>=6.4.0
```

---

### Fase 3: Configurar Flutter App

#### 3.1. Adicionar Dependências
Editar `mobile/van_escolar/pubspec.yaml`:

```yaml
dependencies:
  flutter:
    sdk: flutter
  
  # Firebase
  firebase_core: ^4.4.0
  firebase_messaging: ^15.1.0
  firebase_auth: ^6.1.4
  
  # Notificações locais
  flutter_local_notifications: ^17.0.0
  
  # Outras dependências existentes...
```

Instalar:
```bash
cd mobile/van_escolar
flutter pub get
```

#### 3.2. Configurar Firebase no Flutter
Criar arquivo: `mobile/van_escolar/lib/core/firebase/firebase_config.dart`

```dart
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_messaging/firebase_messaging.dart';
import 'package:flutter/foundation.dart';

/// Configuração do Firebase para Van Escolar
class FirebaseConfig {
  static Future<void> initialize() async {
    try {
      await Firebase.initializeApp();
      debugPrint('✅ Firebase initialized successfully');
      
      // Configurar FCM
      await _setupFCM();
    } catch (e) {
      debugPrint('❌ Firebase initialization error: $e');
      rethrow;
    }
  }
  
  static Future<void> _setupFCM() async {
    final messaging = FirebaseMessaging.instance;
    
    // Solicitar permissão (iOS)
    await messaging.requestPermission(
      alert: true,
      announcement: false,
      badge: true,
      carPlay: false,
      criticalAlert: false,
      provisional: false,
      sound: true,
    );
    
    // Configurar canal de notificação (Android)
    await _createNotificationChannel();
    
    // Obter token FCM
    final token = await messaging.getToken();
    debugPrint('📱 FCM Token: $token');
    
    // Salvar token no backend (implementar)
    if (token != null) {
      await _saveTokenToBackend(token);
    }
    
    // Listener para token refresh
    messaging.onTokenRefresh.listen(_saveTokenToBackend);
    
    // Handler para mensagens em foreground
    FirebaseMessaging.onMessage.listen(_handleForegroundMessage);
    
    // Handler para clique em notificação
    FirebaseMessaging.onMessageOpenedApp.listen(_handleMessageOpenedApp);
    
    // Verificar se app abriu via notificação
    final initialMessage = await messaging.getInitialMessage();
    if (initialMessage != null) {
      _handleInitialMessage(initialMessage);
    }
  }
  
  static Future<void> _createNotificationChannel() async {
    // Android 8.0+ requer canais de notificação
    // Implementar com flutter_local_notifications se necessário
  }
  
  static Future<void> _saveTokenToBackend(String token) async {
    // TODO: Enviar token para API backend
    // await ApiService.registerFCMToken(token);
    debugPrint('💾 Token saved to backend: $token');
  }
  
  static void _handleForegroundMessage(RemoteMessage message) {
    debugPrint('📬 Foreground message: ${message.notification?.title}');
    // Mostrar notificação local se necessário
  }
  
  static void _handleMessageOpenedApp(RemoteMessage message) {
    debugPrint('👆 Message opened app: ${message.data}');
    // Navegar para tela específica baseada no data
  }
  
  static void _handleInitialMessage(RemoteMessage message) {
    debugPrint('🚀 Initial message: ${message.data}');
    // Processar dados da notificação inicial
  }
  
  /// Obter token FCM atual
  static Future<String?> getToken() async {
    return FirebaseMessaging.instance.getToken();
  }
  
  /// Inscrever em tópico
  static Future<void> subscribeToTopic(String topic) async {
    await FirebaseMessaging.instance.subscribeToTopic(topic);
    debugPrint('📌 Subscribed to topic: $topic');
  }
  
  /// Cancelar inscrição em tópico
  static Future<void> unsubscribeFromTopic(String topic) async {
    await FirebaseMessaging.instance.unsubscribeFromTopic(topic);
    debugPrint('🔓 Unsubscribed from topic: $topic');
  }
}
```

#### 3.3. Configurar AndroidManifest.xml
Editar `mobile/van_escolar/android/app/src/main/AndroidManifest.xml`:

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    
    <!-- Permissões para FCM -->
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
    <uses-permission android:name="android.permission.VIBRATE"/>
    
    <application
        android:label="Van Escolar"
        android:name="${applicationName}"
        android:icon="@mipmap/ic_launcher">
        
        <!-- Firebase Cloud Messaging -->
        <meta-data
            android:name="com.google.firebase.messaging.default_notification_channel_id"
            android:value="high_importance_channel" />
        
        <meta-data
            android:name="com.google.firebase.messaging.default_notification_sound"
            android:value="default" />
        
        <meta-data
            android:name="com.google.firebase.messaging.default_notification_color"
            android:resource="@color/notification_color" />
        
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop"
            android:theme="@style/LaunchTheme"
            android:configChanges="orientation|keyboardHidden|keyboard|screenSize|smallestScreenSize|locale|layoutDirection|fontScale|screenLayout|density|uiMode"
            android:hardwareAccelerated="true"
            android:windowSoftInputMode="adjustResize">
            
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        
        <!-- Don't delete the meta-data below -->
        <meta-data
            android:name="flutterEmbedding"
            android:value="2" />
    </application>
</manifest>
```

#### 3.4. Atualizar MainActivity.kt
Editar `mobile/van_escolar/android/app/src/main/kotlin/com/example/van_escolar/MainActivity.kt`:

```kotlin
package com.vanescolar.app

import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugins.firebase.messaging.FlutterFirebaseMessagingPlugin

class MainActivity: FlutterActivity() {
    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        
        // Registrar Firebase Messaging
        FlutterFirebaseMessagingPlugin.setFirebaseMessagingBackgroundExecutor(
            flutterEngine.dartExecutor.binaryMessenger
        )
    }
}
```

#### 3.5. Atualizar main.dart
Editar `mobile/van_escolar/lib/main.dart`:

```dart
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'core/firebase/firebase_config.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  
  // Inicializar Firebase
  await FirebaseConfig.initialize();
  
  runApp(
    const ProviderScope(
      child: VanEscolarApp(),
    ),
  );
}
```

---

### Fase 4: Testar Notificações

#### 4.1. Testar via Console Firebase
```
1. Firebase Console → Cloud Messaging
2. Clique em: New notification
3. Preencher:
   - Title: Teste de Notificação
   - Body: Esta é uma notificação de teste
4. Target: User segment → App instance
5. Enviar
```

#### 4.2. Testar via API Backend
```bash
# Endpoint de teste
curl -X POST http://SEU_IP_OCI:8080/api/notificacoes/send-test \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer SEU_TOKEN" \
  -d '{"token": "FCM_TOKEN_DO_DISPOSITIVO"}'
```

#### 4.3. Testar via Script Python
```python
# test_firebase.py
from app.services.firebase_service import firebase_service

# Testar envio
success = firebase_service.send_notification(
    token="FCM_TOKEN_AQUI",
    title="🧪 Teste",
    body="Notificação de teste enviada com sucesso!",
    data={"type": "test"}
)

print(f"Success: {success}")
```

---

## 📊 Tipos de Notificações

| Tipo | De → Para | Gatilho | Dados |
|------|-----------|---------|-------|
| `motorista_chegada` | Motorista → Responsável | Check-in no local | `local`, `timestamp` |
| `nova_viagem` | Sistema → Empresa | Nova viagem criada | `motorista`, `passageiros` |
| `pagamento` | Empresa → Responsável | Pagamento confirmado | `valor`, `status` |
| `lembrete` | Sistema → Responsável | 30min antes do horário | `viagem_id` |
| `alerta` | Empresa → Todos | Alerta urgente | `urgency`, `message` |

---

## 🔐 Segurança

### Service Account
```bash
# NUNCA versionar o arquivo de service account
echo "firebase-service-account.json" >> .gitignore

# Restringir permissões no Firebase Console:
# Project Settings → Service accounts → Generate new private key
# Usar apenas para Cloud Messaging
```

### Regras de Segurança (Firestore se usar)
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /notifications/{notificationId} {
      allow read, write: if request.auth != null && 
                           request.auth.uid == resource.data.userId;
    }
  }
}
```

---

## 🐛 Troubleshooting

### Problema: Firebase não inicializa
```dart
// Verificar google-services.json
// Deve estar em: android/app/google-services.json
// Package name deve bater: com.vanescolar.app

// Logs
flutter run --verbose
# Procurar por "Firebase" nos logs
```

### Problema: Token FCM não gera
```bash
# Verificar permissões Android
# AndroidManifest.xml deve ter:
# <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>

# Solicitar permissão em runtime (Android 13+)
# Usar package: permission_handler
```

### Problema: Notificação não chega
```
1. Verificar token FCM no Firebase Console
2. Testar via Console Firebase → Cloud Messaging
3. Verificar logs do backend
4. Verificar se Firebase Admin SDK inicializou
```

---

## ✅ Checklist de Configuração

```
□ Projeto Firebase criado/selecionado
□ Cloud Messaging habilitado
□ Service Account gerada e salva
□ google-services.json no Android app
□ firebase-admin no requirements.txt
□ FirebaseService implementado
□ NotificationService implementado
□ Rotas de notificação criadas
□ firebase_messaging no pubspec.yaml
□ FirebaseConfig no Flutter
□ AndroidManifest configurado
□ Permissões Android concedidas
□ Token FCM registrado no backend
□ Notificações de teste enviadas
```

---

## 📞 Suporte

- **Firebase Docs:** https://firebase.google.com/docs
- **FCM Guide:** https://firebase.google.com/docs/cloud-messaging
- **Firebase Admin SDK:** https://firebase.google.com/docs/admin/setup
- **Flutter Firebase:** https://firebase.flutter.dev/

---

**Versão do Agente:** 1.0.0  
**Última Atualização:** 2026-03-02  
**Compatibilidade:** Firebase SDK 2026, Flutter 3.x, Python 3.11, FastAPI
