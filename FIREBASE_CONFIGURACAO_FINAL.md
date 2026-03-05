# 🔔 Guia de Configuração do Firebase - NOTIFICAÇÕES PUSH

## ✅ Correções Implementadas

Todas as correções necessárias para o funcionamento das notificações push foram implementadas:

### 1. ✅ Android Gradle Plugin
- **Arquivo:** `mobile/van_escolar/android/app/build.gradle.kts`
- **Mudança:** Adicionado plugin `com.google.gms.google-services`
- **Status:** ✅ Concluído

### 2. ✅ Banco de Dados
- **Arquivo:** `python/app/models/auth_models.py`
- **Mudança:** Adicionado campo `fcm_token` na model `Usuario`
- **Status:** ✅ Concluído

### 3. ✅ Migration
- **Arquivo:** `python/app/database/migrations.py`
- **Mudança:** Adicionado migration para criar coluna `fcm_token`
- **Status:** ✅ Concluído

### 4. ✅ Repository
- **Arquivo:** `python/app/repositories/auth_repositories.py`
- **Mudança:** Implementados métodos `update_fcm_token()` e `get_fcm_token()`
- **Status:** ✅ Concluído

### 5. ✅ Endpoint Backend
- **Arquivo:** `python/app/routes/notification_routes.py`
- **Mudança:** Implementado salvamento do token no endpoint `/register-fcm-token`
- **Status:** ✅ Concluído

### 6. ✅ Mobile Integration
- **Arquivo:** `mobile/van_escolar/lib/core/firebase/firebase_config.dart`
- **Mudança:** Implementado envio do token FCM para o backend
- **Status:** ✅ Concluído

### 7. ✅ NotificationService
- **Arquivo:** `python/app/services/notification_service.py`
- **Mudança:** Corrigido import do `UsuarioRepository`
- **Status:** ✅ Concluído

### 8. ✅ ApiException Mobile
- **Arquivo:** `mobile/van_escolar/lib/data/services/notification_api_service.dart`
- **Mudança:** Criada classe `ApiException` para tratamento de erros
- **Status:** ✅ Concluído

---

## 🚀 Como Testar

### Passo 1: Executar Migrações no Banco

```bash
cd python

# O banco será atualizado automaticamente ao iniciar a API
# Ou execute manualmente:
python -c "
from app.database.connection import SessionLocal
from app.database.migrations import run_migrations

db = SessionLocal()
run_migrations(db, is_sqlite=True)
db.close()

print('✅ Migrações executadas com sucesso!')
print('✅ Coluna fcm_token adicionada na tabela usuarios')
"
```

### Passo 2: Iniciar Backend

```bash
cd python
python -m uvicorn app.main:app --reload --port 8000
```

### Passo 3: Configurar URL da API no Mobile

Edite o arquivo:
`mobile/van_escolar/lib/core/firebase/firebase_config.dart`

Na linha 11, altere a URL conforme necessário:

```dart
// Para desenvolvimento local (emulador Android):
static const String apiBaseUrl = 'http://10.0.2.2:8000';

// Para desenvolvimento local (iOS Simulator):
static const String apiBaseUrl = 'http://localhost:8000';

// Para dispositivo físico na mesma rede:
static const String apiBaseUrl = 'http://192.168.X.X:8000';

// Para produção:
static const String apiBaseUrl = 'https://sua-api.com';
```

### Passo 4: Build no Mobile

```bash
cd mobile/van_escolar

# Limpar build anterior
flutter clean

# Obter dependências
flutter pub get

# Rodar em modo debug
flutter run

# Ou build de release
flutter build apk --release
```

### Passo 5: Testar Notificações

#### Teste 1: Verificar Registro do Token

1. Inicie o app no celular/emulador
2. Faça login com um usuário
3. Verifique os logs:
   ```
   📱 FCM Token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   ✅ Token salvo no backend: FCM token registered successfully
   ```

#### Teste 2: Verificar Token no Banco

```sql
-- Verificar se token foi salvo
SELECT id, email, fcm_token FROM usuarios WHERE email='teste@email.com';

-- Deve retornar o token FCM
```

#### Teste 3: Enviar Notificação de Teste

```bash
# Obter token do banco
TOKEN_FCM=$(python -c "
import sqlite3
conn = sqlite3.connect('van_escolar.db')
cursor = conn.cursor()
cursor.execute('SELECT fcm_token FROM usuarios WHERE email=\"teste@email.com\"')
result = cursor.fetchone()
print(result[0] if result else '')
conn.close()
")

# Fazer login para obter JWT
TOKEN_JWT=$(curl -s -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"login":"teste@email.com","senha":"senha123"}' | \
  python -c "import sys, json; print(json.load(sys.stdin)['token'])")

# Enviar notificação de teste
curl -X POST "http://localhost:8000/api/notificacoes/send-test?token=$TOKEN_FCM" \
  -H "Authorization: Bearer $TOKEN_JWT"

# Deve retornar: {"message": "Test notification sent"}
```

#### Teste 4: Verificar Recebimento no Mobile

No dispositivo/emulador, deve aparecer uma notificação:
- **Título:** 🧪 Notificação de Teste
- **Corpo:** Esta é uma notificação de teste do Firebase

---

## 🔍 Debug de Problemas

### Problema: Token não está sendo salvo

**Sintoma:** Logs mostram "❌ Erro ao salvar token"

**Soluções:**

1. **Verificar se backend está rodando:**
   ```bash
   curl http://localhost:8000/health
   # Deve retornar: {"status": "healthy", ...}
   ```

2. **Verificar se usuário está autenticado:**
   ```dart
   // No firebase_config.dart, adicionar logs:
   debugPrint('User: ${user?.email}');
   debugPrint('ID Token: $idToken');
   ```

3. **Testar endpoint manualmente:**
   ```bash
   curl -X POST http://localhost:8000/api/notificacoes/register-fcm-token \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer SEU_TOKEN_JWT" \
     -d '{"token":"test_token_123"}'
   ```

### Problema: Notificação não chega

**Sintoma:** Token salvo, mas notificação não aparece

**Soluções:**

1. **Verificar se Firebase está configurado:**
   ```bash
   # Verificar arquivo google-services.json
   ls mobile/van_escolar/android/app/google-services.json
   ```

2. **Verificar se plugin Google Services está aplicado:**
   ```bash
   grep "google-services" mobile/van_escolar/android/app/build.gradle.kts
   ```

3. **Testar envio direto pelo Firebase Console:**
   - Acesse: https://console.firebase.google.com/
   - Projeto: van-escolar-46ed7
   - Engage → Cloud Messaging → New campaign
   - Enviar notificação de teste

### Problema: Build falha no Android

**Sintoma:** Erro no Gradle relacionado ao Firebase

**Solução:**

```bash
cd mobile/van_escolar/android

# Limpar cache
./gradlew clean

# Rebuild
./gradlew build

# Voltar para Flutter
cd ..
flutter clean
flutter pub get
flutter run
```

---

## 📊 Fluxo Completo

```
┌─────────────────┐
│ 1. App Inicia   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 2. Firebase     │
│    Initialize   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 3. Obter Token  │
│    FCM          │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 4. Salvar Token │
│    no Backend   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 5. Backend      │
│    salva no DB  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 6. Quando       │
│    notificar    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 7. Backend      │
│    busca token  │
│    no DB        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 8. Backend      │
│    envia via    │
│    Firebase API │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 9. Firebase     │
│    entrega no   │
│    dispositivo  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 10. Usuário     │
│     recebe      │
│     notificação │
└─────────────────┘
```

---

## 🔐 Configurações de Produção

### 1. URL da API

No arquivo `firebase_config.dart`:

```dart
// Usar variável de ambiente ou flavor
static const String apiBaseUrl = String.fromEnvironment(
  'API_URL',
  defaultValue: 'https://api.vanescolar.com.br',
);
```

### 2. Firebase Service Account

No backend, usar variável de ambiente:

```bash
# .env em produção
FIREBASE_CREDENTIALS_PATH=/secure/path/firebase-service-account.json
```

```python
# firebase_service.py
service_account_path = Path(os.getenv('FIREBASE_CREDENTIALS_PATH'))
```

### 3. Security Rules

No Firebase Console:
- Habilitar apenas domínios autorizados
- Configurar quotas de envio
- Monitorar uso da API

---

## 📋 Checklist de Validação

- [ ] Backend: Coluna `fcm_token` existe na tabela `usuarios`
- [ ] Backend: Endpoint `/register-fcm-token` salva token no banco
- [ ] Mobile: Plugin `google-services` aplicado no Gradle
- [ ] Mobile: Token FCM é obtido ao iniciar app
- [ ] Mobile: Token é enviado para backend após login
- [ ] Mobile: Token é atualizado quando há refresh
- [ ] Backend: Notificações são enviadas via `firebase_service.send_notification()`
- [ ] Dispositivo: Notificações são recebidas corretamente

---

## 🎯 Próximos Passos

1. **Testar em dispositivo físico**
   - Build de release
   - Instalar em Android real
   - Verificar permissões

2. **Implementar notificações por tipo**
   - `notify_motorista_chegada()`
   - `notify_empresa_nova_viagem()`
   - `notify_responsavel_pagamento()`

3. **Adicionar histórico de notificações**
   - Salvar no banco de dados
   - Tela de notificações no mobile
   - Marcar como lida/não lida

4. **Configurar tópicos**
   - Inscrição por tipo de usuário
   - Envio de notificações em massa
   - Segmentação

---

**Status:** ✅ **Integração Completa**  
**Data:** Março 2026  
**Próxima Revisão:** Após testes em produção
