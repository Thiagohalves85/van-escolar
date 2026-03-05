# 🔍 Análise Completa da Integração Firebase

## 📊 Status Geral

| Componente | Status | Observações |
|------------|--------|-------------|
| **Backend - Firebase Admin SDK** | ⚠️ Parcial | Configurado mas requer ajustes |
| **Mobile - Firebase Core** | ⚠️ Parcial | Configuração incompleta no Gradle |
| **Mobile - FCM Setup** | ⚠️ Parcial | Token não está sendo salvo no backend |
| **Backend - Envio de Notificações** | ✅ Funcional | Service implementado |
| **Backend - Registro de Token** | ❌ Não Implementado | Endpoint existe mas não salva no DB |
| **Mobile - Recebimento** | ⚠️ Parcial | Handlers implementados mas sem integração completa |

---

## 🔴 Issues Críticas Encontradas

### 1. **Google Services Plugin Não Aplicado no Android**

**Arquivo:** `mobile/van_escolar/android/app/build.gradle.kts`

**Problema:** O plugin do Google Services não está aplicado, o que é **obrigatório** para Firebase funcionar no Android.

**Solução:**
```kotlin
plugins {
    id("com.android.application")
    id("kotlin-android")
    id("dev.flutter.flutter-gradle-plugin")
    id("com.google.gms.google-services") // ← ADICIONAR ESTA LINHA
}
```

**Ou na forma antiga:**
```kotlin
// No final do arquivo
apply(plugin = "com.google.gms.google-services")
```

---

### 2. **Token FCM Não Está Sendo Salvo no Backend**

**Arquivos Envolvidos:**
- `mobile/van_escolar/lib/core/firebase/firebase_config.dart` (linha 69)
- `python/app/routes/notification_routes.py` (linha 47-54)

**Problema:**
1. No mobile, o código está **comentado**: `// await ApiService.registerFCMToken(token);`
2. No backend, o endpoint `/api/notificacoes/register-fcm-token` apenas loga mas **não salva no banco**

**Impacto:** As notificações push **NÃO FUNCIONAM** porque o backend não tem os tokens dos dispositivos.

**Solução Mobile:**
```dart
static Future<void> _saveTokenToBackend(String token) async {
  final user = FirebaseAuth.instance.currentUser;
  if (user == null) return;
  
  final idToken = await user.getIdToken();
  
  await Dio().post(
    'http://localhost:8000/api/notificacoes/register-fcm-token',
    data: {'token': token},
    options: Options(
      headers: {'Authorization': 'Bearer $idToken'},
    ),
  );
}
```

**Solução Backend:**
```python
# python/app/routes/notification_routes.py
@router.post("/register-fcm-token", ...)
async def register_fcm_token(
    token_data: FCMTokenRegister,
    current_user = Depends(get_current_user)
):
    usuario_id = current_user['usuario_id']
    
    # Salvar token no banco
    repo = UsuarioRepository()
    await repo.update_fcm_token(usuario_id, token_data.token)
    
    return {"message": "FCM token registered successfully"}
```

---

### 3. **Repositório UsuarioRepository Não Existe**

**Arquivo:** `python/app/services/notification_service.py` (linha 10)

**Problema:** Importação de repositório inexistente:
```python
from app.repositories.usuario_repository import UsuarioRepository
```

**Solução:** Criar o repositório ou usar o `UsuarioRepository` do módulo de auth.

---

### 4. **Modelo Usuario Não Tem Campo fcm_token**

**Arquivo:** `python/app/models/auth_models.py`

**Problema:** A tabela `usuarios` não tem coluna para armazenar FCM tokens.

**Solução:**
```python
# Adicionar na model Usuario
fcm_token = Column(String(255), nullable=True)
```

**Migration:**
```sql
ALTER TABLE usuarios ADD COLUMN fcm_token VARCHAR(255);
```

---

### 5. **Firebase no Mobile Está Parcialmente Mockado**

**Arquivo:** `mobile/van_escolar/lib/main.dart` (linha 36)

**Problema:** Comentário indica que Firebase está mockado:
```dart
// Ignoramos o Firebase real temporariamente para rodar o Mock da UI no Emulador
debugPrint("Utilizando Auth Mocked Service em vez de Firebase Nativo");
```

**Impacto:** Notificações não funcionam em ambiente de desenvolvimento.

**Solução:** Remover o mock quando for usar Firebase real.

---

## ✅ O Que Está Funcionando

### 1. **Firebase Admin SDK no Backend**
- ✅ `firebase-admin>=6.4.0` instalado
- ✅ `firebase-service-account.json` configurado
- ✅ `FirebaseService` implementado corretamente
- ✅ Método `send_notification()` funcional
- ✅ Método `send_multicast()` para múltiplos dispositivos

### 2. **Configuração Firebase Console**
- ✅ Projeto criado: `van-escolar-46ed7`
- ✅ `google-services.json` configurado corretamente
- ✅ `firebase-service-account.json` gerado
- ✅ Service Account: `firebase-adminsdk-fbsvc@van-escolar-46ed7.iam.gserviceaccount.com`

### 3. **Mobile - Firebase Config**
- ✅ `firebase_core: ^4.4.0` instalado
- ✅ `firebase_messaging: 16.1.1` instalado
- ✅ `FirebaseConfig.initialize()` implementado
- ✅ Permissões no AndroidManifest.xml
- ✅ Handlers de foreground/background configurados

### 4. **Backend - Notification Service**
- ✅ `NotificationService` com métodos de negócio
- ✅ `notify_motorista_chegada()`
- ✅ `notify_empresa_nova_viagem()`
- ✅ Integração com `firebase_service.send_notification()`

---

## 🔧 Correções Necessárias (Passo a Passo)

### Passo 1: Corrigir Android Gradle

**Arquivo:** `mobile/van_escolar/android/app/build.gradle.kts`

```kotlin
plugins {
    id("com.android.application")
    id("kotlin-android")
    id("dev.flutter.flutter-gradle-plugin")
    id("com.google.gms.google-services") // ← ADICIONAR
}
```

### Passo 2: Adicionar Campo fcm_token no Banco

**Backend Migration:**
```python
# python/app/database/migrations.py
migrations_existentes = [
    """ALTER TABLE usuarios ADD COLUMN cpf_cnpj VARCHAR(20)""",
    """ALTER TABLE usuarios ADD COLUMN primeiro_acesso BOOLEAN DEFAULT false""",
    """ALTER TABLE usuarios ADD COLUMN fcm_token VARCHAR(255)""",  # ← ADICIONAR
]
```

**Model:**
```python
# python/app/models/auth_models.py
class Usuario(Base):
    # ... existing fields ...
    fcm_token = Column(String(255), nullable=True)
```

### Passo 3: Implementar Registro de Token no Backend

**Repository:**
```python
# python/app/repositories/auth_repositories.py
class UsuarioRepository:
    # ... existing methods ...
    
    def update_fcm_token(self, usuario_id: str, token: str) -> bool:
        usuario = self.get_by_id(usuario_id)
        if usuario:
            usuario.fcm_token = token
            self.db.commit()
            return True
        return False
```

**Route:**
```python
# python/app/routes/notification_routes.py
@router.post("/register-fcm-token", ...)
async def register_fcm_token(
    token_data: FCMTokenRegister,
    current_user = Depends(get_current_user)
):
    usuario_id = current_user['usuario_id']
    repo = UsuarioRepository(db)
    success = repo.update_fcm_token(usuario_id, token_data.token)
    
    if success:
        return {"message": "FCM token registered successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to register token")
```

### Passo 4: Implementar Envio do Token no Mobile

**Mobile:**
```dart
// mobile/van_escolar/lib/core/firebase/firebase_config.dart
static Future<void> _saveTokenToBackend(String token) async {
  try {
    final user = FirebaseAuth.instance.currentUser;
    if (user == null) return;
    
    final idToken = await user.getIdToken();
    
    final response = await Dio().post(
      'http://localhost:8000/api/notificacoes/register-fcm-token',
      data: {'token': token},
      options: Options(
        headers: {
          'Authorization': 'Bearer $idToken',
          'Content-Type': 'application/json',
        },
      ),
    );
    
    debugPrint('✅ Token salvo no backend: ${response.data}');
  } catch (e) {
    debugPrint('❌ Erro ao salvar token: $e');
  }
}
```

### Passo 5: Corrigir NotificationService

**Backend:**
```python
# python/app/services/notification_service.py
from app.repositories.auth_repositories import UsuarioRepository

class NotificationService:
    def __init__(self):
        self.db = SessionLocal()
        self.usuario_repo = UsuarioRepository(self.db)
```

---

## 📱 Fluxo Completo de Notificação

### Fluxo Atual (Quebrado)
```
1. App Mobile inicia → Firebase Config OK ✅
2. App obtém FCM Token → OK ✅
3. App tenta salvar token no backend → ❌ COMENTADO
4. Backend recebe → ❌ NÃO SALVA NO DB
5. Backend tenta enviar notificação → ❌ SEM TOKEN
6. Usuário não recebe notificação → ❌
```

### Fluxo Corrigido
```
1. App Mobile inicia → Firebase Config OK ✅
2. App obtém FCM Token → OK ✅
3. App salva token no backend → ✅ IMPLEMENTADO
4. Backend salva no banco → ✅ fcm_token na tabela usuarios
5. Backend envia notificação → ✅ firebase_service.send_notification()
6. Firebase entrega no dispositivo → ✅
7. Usuário recebe notificação → ✅
```

---

## 🧪 Testes de Validação

### Teste 1: Verificar Configuração Android

```bash
cd mobile/van_escolar/android/app
# Verificar se plugin está aplicado
grep "google-services" build.gradle.kts
```

### Teste 2: Verificar Token FCM no Mobile

```dart
// Adicionar no firebase_config.dart
final token = await FirebaseMessaging.instance.getToken();
debugPrint('FCM Token: $token');
// Deve imprimir um token válido
```

### Teste 3: Verificar Registro no Backend

```bash
# Backend log deve mostrar:
"FCM token registered for user {usuario_id}"
```

### Teste 4: Enviar Notificação de Teste

```bash
# Obter token do usuário no banco
SELECT fcm_token FROM usuarios WHERE email='teste@email.com';

# Enviar notificação
curl -X POST "http://localhost:8000/api/notificacoes/send-test?token={TOKEN}" \
  -H "Authorization: Bearer {TOKEN_JWT}"
```

---

## 📋 Checklist de Correção

- [ ] **Android:** Adicionar `id("com.google.gms.google-services")` no build.gradle
- [ ] **Banco:** Adicionar coluna `fcm_token` na tabela `usuarios`
- [ ] **Model:** Adicionar campo `fcm_token` na model `Usuario`
- [ ] **Repository:** Implementar método `update_fcm_token()`
- [ ] **Backend Route:** Implementar salvamento do token no endpoint `/register-fcm-token`
- [ ] **Mobile:** Descomentar e implementar `_saveTokenToBackend()`
- [ ] **NotificationService:** Corrigir import do `UsuarioRepository`
- [ ] **Testes:** Validar fluxo completo de notificação

---

## 🔐 Configurações de Segurança

### Backend

1. **firebase-service-account.json:**
   - ✅ Armazenado em local seguro
   - ⚠️ **NÃO** commitar no Git (adicionar ao .gitignore)
   - ✅ Usar variável de ambiente em produção: `FIREBASE_CREDENTIALS`

2. **Firebase Console:**
   - ✅ Service Account configurada
   - ✅ Cloud Messaging API habilitada
   - ⚠️ Verificar quotas e limites

### Mobile

1. **google-services.json:**
   - ✅ Commit permitido (é público por natureza)
   - ✅ Contém `project_id` e `api_key`

2. **AndroidManifest.xml:**
   - ✅ Permissões de internet e notificação
   - ✅ Meta-data do Firebase configurada

---

## 📊 Resumo Executivo

### O Que Funciona
- ✅ Firebase Admin SDK no backend
- ✅ Configuração Firebase Console
- ✅ Service de envio de notificações
- ✅ Mobile com Firebase inicializado

### O Que Não Funciona
- ❌ Plugin Google Services no Android
- ❌ Salvamento de token FCM no backend
- ❌ Campo `fcm_token` no banco de dados
- ❌ Integração completa mobile-backend

### Impacto
- **Notificações Push:** **NÃO FUNCIONAM**
- **Autenticação Firebase:** **Parcialmente funcional** (mock em desenvolvimento)

### Prioridade
- 🔴 **ALTA:** Correções necessárias para notificações funcionarem
- 🟡 **MÉDIA:** Melhorar tratamento de erros e logs
- 🟢 **BAIXA:** Otimizações e features adicionais

---

**Data da Análise:** Março 2026  
**Status:** ⚠️ **Requer Correções**  
**Próximos Passos:** Seguir checklist de correção acima
