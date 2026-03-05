# Van Escolar API - Documentação Swagger

## Visão Geral

API de gerenciamento de transporte escolar desenvolvida em Python com FastAPI.

**Base URL (desenvolvimento):** `http://localhost:8000/api`  
**Base URL (produção):** `http://seu-dominio.com/api`

---

## Autenticação

A API usa **JWT Bearer Token** para autenticação.

### Como usar:
1. Faça login ou registro para obter um token
2. Inclua o token no header das requisições protegidas:
   ```
   Authorization: Bearer SEU_TOKEN_AQUI
   ```

---

## Endpoints

### 🔐 Autenticação

#### 1. Registrar Usuário

**POST** `/api/auth/register`

Registra um novo usuário no sistema.

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "responsavel@email.com",
    "senha": "senha123",
    "tipo_usuario": "RESPONSAVEL"
  }'
```

**Request Body:**
```json
{
  "email": "responsavel@email.com",
  "senha": "senha123",
  "tipo_usuario": "RESPONSAVEL"
}
```

**Success Response (201 Created):**
```json
{
  "message": "Usuário registrado com sucesso",
  "user_id": "abc123def456"
}
```

**Error Responses:**
```json
// 409 Conflict - Email já cadastrado
{
  "detail": "Email já está em uso"
}

// 500 Internal Server Error
{
  "detail": "Erro interno: descrição do erro"
}
```

---

#### 2. Registrar Empresa

**POST** `/api/auth/register/empresa`

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/auth/register/empresa \
  -H "Content-Type: application/json" \
  -d '{
    "email": "empresa@transporte.com.br",
    "senha": "senha123",
    "nome": "Transporte Escolar LTDA",
    "cnpj": "12.345.678/0001-90"
  }'
```

**Request Body:**
```json
{
  "email": "empresa@transporte.com.br",
  "senha": "senha123",
  "nome": "Transporte Escolar LTDA",
  "cnpj": "12.345.678/0001-90"
}
```

**Success Response (201 Created):**
```json
{
  "message": "Usuário registrado com sucesso",
  "user_id": "abc123def456",
  "tipo_usuario": "EMPRESA"
}
```

---

#### 3. Registrar Responsável

**POST** `/api/auth/register/responsavel`

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/auth/register/responsavel \
  -H "Content-Type: application/json" \
  -d '{
    "email": "mae@email.com",
    "senha": "senha123",
    "nome": "Maria Silva",
    "cpf": "123.456.789-00",
    "telefone": "(11) 98765-4321"
  }'
```

**Success Response (201 Created):**
```json
{
  "message": "Usuário registrado com sucesso",
  "user_id": "abc123def456",
  "tipo_usuario": "RESPONSAVEL"
}
```

---

#### 4. Registrar Motorista

**POST** `/api/auth/register/motorista`

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/auth/register/motorista \
  -H "Content-Type: application/json" \
  -d '{
    "email": "motorista@email.com",
    "senha": "senha123",
    "nome": "João Santos",
    "cpf": "123.456.789-00",
    "cnh": "12345678900"
  }'
```

**Success Response (201 Created):**
```json
{
  "message": "Usuário registrado com sucesso",
  "user_id": "abc123def456",
  "tipo_usuario": "MOTORISTA"
}
```

---

#### 5. Login

**POST** `/api/auth/login`

Realiza login e retorna tokens de acesso.

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "responsavel@email.com",
    "senha": "senha123"
  }'
```

**Request Body:**
```json
{
  "email": "responsavel@email.com",
  "senha": "senha123"
}
```

**Success Response (200 OK):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expires_in": 3600,
  "usuario_id": "abc123def456",
  "tipo_usuario": "RESPONSAVEL"
}
```

**Error Responses:**
```json
// 401 Unauthorized - Credenciais inválidas
{
  "detail": "Credenciais inválidas"
}

// 429 Too Many Requests - Limite de tentativas
{
  "detail": "Muitas tentativas. Tente novamente em 60 segundos"
}
```

---

#### 6. Refresh Token

**POST** `/api/auth/refresh`

Renova o access token usando o refresh token.

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/auth/refresh \
  -H "Content-Type: application/json" \
  -d '{
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }'
```

**Success Response (200 OK):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expires_in": 3600,
  "usuario_id": "abc123def456",
  "tipo_usuario": "RESPONSAVEL"
}
```

**Error Response (401 Unauthorized):**
```json
{
  "detail": "Refresh token inválido ou expirado"
}
```

---

#### 7. Obter Perfil do Usuário

**GET** `/api/auth/me`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
{
  "id": "abc123def456",
  "email": "responsavel@email.com",
  "tipo_usuario": "RESPONSAVEL",
  "ativo": true,
  "perfil_id": "perfil123",
  "empresa_id": null,
  "motorista_id": null,
  "responsavel_id": "resp123"
}
```

**Error Response (404 Not Found):**
```json
{
  "detail": "Usuário não encontrado"
}
```

---

### 👨‍👩‍👧‍👦 Responsável

#### 8. Cadastrar Responsável

**POST** `/api/responsaveis/`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/responsaveis/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "nome": "Maria Silva",
    "cpf": "123.456.789-00",
    "telefone": "(11) 98765-4321",
    "email": "maria@email.com"
  }'
```

**Success Response (201 Created):**
```json
{
  "id": "resp123",
  "nome": "Maria Silva",
  "cpf": "123.456.789-00",
  "telefone": "(11) 98765-4321",
  "email": "maria@email.com",
  "ativo": true,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

---

#### 9. Cadastrar Criança

**POST** `/api/responsaveis/{responsavel_id}/criancas`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/responsaveis/resp123/criancas \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "nome": "Pedro Silva",
    "data_nascimento": "2015-05-20",
    "escola": "Escola Municipal Santos Dumont",
    "serie": "5º ano"
  }'
```

**Success Response (201 Created):**
```json
{
  "id": "crianca123",
  "nome": "Pedro Silva",
  "data_nascimento": "2015-05-20T00:00:00Z",
  "escola": "Escola Municipal Santos Dumont",
  "serie": "5º ano",
  "responsavel_principal_id": "resp123",
  "ativa": true,
  "created_at": "2024-01-15T10:35:00Z",
  "updated_at": "2024-01-15T10:35:00Z"
}
```

**Error Response (400 Bad Request):**
```json
{
  "detail": "data_nascimento deve estar no formato YYYY-MM-DD"
}
```

---

#### 10. Listar Crianças

**GET** `/api/responsaveis/{responsavel_id}/criancas`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/responsaveis/resp123/criancas \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
[
  {
    "id": "crianca123",
    "nome": "Pedro Silva",
    "data_nascimento": "2015-05-20T00:00:00Z",
    "escola": "Escola Municipal Santos Dumont",
    "serie": "5º ano",
    "responsavel_principal_id": "resp123",
    "ativa": true,
    "created_at": "2024-01-15T10:35:00Z",
    "updated_at": "2024-01-15T10:35:00Z"
  }
]
```

---

#### 11. Cancelar Dia de Transporte

**POST** `/api/responsaveis/{responsavel_id}/criancas/{crianca_id}/cancelar-dia`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/responsaveis/resp123/criancas/crianca123/cancelar-dia \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "data": "2024-01-20",
    "motorista_id": "motorista456"
  }'
```

**Success Response (200 OK):**
```json
{
  "message": "Cancelamento registrado e notificado com sucesso"
}
```

---

#### 12. Obter Van da Criança

**GET** `/api/responsaveis/{responsavel_id}/criancas/{crianca_id}/van`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/responsaveis/resp123/criancas/crianca123/van \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
{
  "van": null,
  "message": "Van não vinculada ou em desenvolvimento"
}
```

**Error Response (403 Forbidden):**
```json
{
  "detail": "Criança não pertence a este responsável"
}
```

---

### 🚐 Motorista

#### 13. Listar Crianças da Van

**GET** `/api/motoristas/{motorista_id}/van/criancas?van_id={van_id}`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET "http://localhost:8000/api/motoristas/motorista456/van/criancas?van_id=van789" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
[
  {
    "id": "crianca123",
    "nome": "Pedro Silva",
    "data_nascimento": "2015-05-20T00:00:00Z",
    "escola": "Escola Municipal Santos Dumont",
    "serie": "5º ano",
    "responsavel_principal_id": "resp123",
    "ativa": true,
    "created_at": "2024-01-15T10:35:00Z",
    "updated_at": "2024-01-15T10:35:00Z"
  }
]
```

---

#### 14. Notificar Busca

**POST** `/api/motoristas/{motorista_id}/notificacoes/busca`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/motoristas/motorista456/notificacoes/busca \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "crianca_id": "crianca123",
    "responsavel_id": "resp123"
  }'
```

**Success Response (200 OK):**
```json
{
  "message": "Notificação de busca enviada com sucesso"
}
```

---

#### 15. Notificar Entrega

**POST** `/api/motoristas/{motorista_id}/notificacoes/entrega`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/motoristas/motorista456/notificacoes/entrega \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "crianca_id": "crianca123",
    "responsavel_id": "resp123"
  }'
```

**Success Response (200 OK):**
```json
{
  "message": "Notificação de entrega enviada com sucesso"
}
```

---

#### 16. Notificar Imprevisto

**POST** `/api/motoristas/{motorista_id}/notificacoes/imprevisto`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/motoristas/motorista456/notificacoes/imprevisto \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "responsavel_id": "resp123",
    "mensagem": "Atraso de 15 minutos devido ao trânsito"
  }'
```

**Success Response (200 OK):**
```json
{
  "message": "Notificação de imprevisto enviada com sucesso"
}
```

---

### 🏢 Empresa

#### 17. Cadastrar Van

**POST** `/api/empresas/{empresa_id}/vans`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/empresas/empresa123/vans \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "placa": "ABC-1234",
    "modelo": "Mercedes-Benz Sprinter",
    "cor": "Branco",
    "capacidade": 20
  }'
```

**Success Response (201 Created):**
```json
{
  "id": "van789",
  "placa": "ABC-1234",
  "modelo": "Mercedes-Benz Sprinter",
  "cor": "Branco",
  "capacidade": 20,
  "empresa_id": "empresa123",
  "motorista_id": null,
  "ativa": true,
  "created_at": "2024-01-15T11:00:00Z",
  "updated_at": "2024-01-15T11:00:00Z"
}
```

---

#### 18. Vincular Motorista à Van

**POST** `/api/empresas/{empresa_id}/vans/{van_id}/motorista`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/empresas/empresa123/vans/van789/motorista \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "motorista_id": "motorista456"
  }'
```

**Success Response (200 OK):**
```json
{
  "message": "Motorista vinculado à Van com sucesso"
}
```

---

#### 19. Vincular Criança à Van

**POST** `/api/empresas/{empresa_id}/vans/{van_id}/criancas`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/empresas/empresa123/vans/van789/criancas \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "crianca_id": "crianca123"
  }'
```

**Success Response (201 Created):**
```json
{
  "message": "Criança vinculada à Van com sucesso"
}
```

---

#### 20. Listar Vans da Empresa

**GET** `/api/empresas/{empresa_id}/vans`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/empresas/empresa123/vans \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
[
  {
    "id": "van789",
    "placa": "ABC-1234",
    "modelo": "Mercedes-Benz Sprinter",
    "cor": "Branco",
    "capacidade": 20,
    "empresa_id": "empresa123",
    "motorista_id": "motorista456",
    "ativa": true,
    "created_at": "2024-01-15T11:00:00Z",
    "updated_at": "2024-01-15T11:00:00Z"
  }
]
```

---

#### 21. Listar Crianças sem Van

**GET** `/api/empresas/{empresa_id}/criancas/sem-van`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/empresas/empresa123/criancas/sem-van \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
[]
```

---

### 🔔 Notificações

#### 22. Listar Notificações do Usuário

**GET** `/api/usuarios/{usuario_id}/notificacoes`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/usuarios/usuario123/notificacoes \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
[
  {
    "id": "notif123",
    "tipo": "MOTORISTA_CHEGADA",
    "mensagem": "O motorista está chegando para buscar seu filho",
    "crianca_id": "crianca123",
    "responsavel_id": "resp123",
    "motorista_id": "motorista456",
    "empresa_id": null,
    "van_id": "van789",
    "lida": false,
    "canal": "APP",
    "created_at": "2024-01-15T12:00:00Z",
    "updated_at": "2024-01-15T12:00:00Z"
  }
]
```

---

#### 23. Marcar Notificação como Lida

**POST** `/api/usuarios/{usuario_id}/notificacoes/{notif_id}/ler`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/usuarios/usuario123/notificacoes/notif123/ler \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
{
  "message": "Notificação lida"
}
```

**Error Response (404 Not Found):**
```json
{
  "detail": "Notificação não encontrada"
}
```

---

#### 24. Registrar Token FCM

**POST** `/api/notificacoes/register-fcm-token`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/notificacoes/register-fcm-token \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "token": "fcm_token_do_dispositivo_aqui"
  }'
```

**Success Response (201 Created):**
```json
{
  "message": "FCM token registered successfully"
}
```

---

#### 25. Obter Notificações (Paginado)

**GET** `/api/notificacoes/?skip=0&limit=20`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X GET "http://localhost:8000/api/notificacoes/?skip=0&limit=20" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
[]
```

---

#### 26. Enviar Notificação de Teste

**POST** `/api/notificacoes/send-test?token={fcm_token}`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request Example:**
```bash
curl -X POST "http://localhost:8000/api/notificacoes/send-test?token=fcm_token_aqui" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Success Response (200 OK):**
```json
{
  "message": "Test notification sent"
}
```

**Error Response (500 Internal Server Error):**
```json
{
  "detail": "Failed to send notification"
}
```

---

### 🏥 Health Check

#### 27. Health Check

**GET** `/health`

Endpoint público para verificar status da API.

**Request Example:**
```bash
curl -X GET http://localhost:8000/health
```

**Success Response (200 OK):**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T12:00:00Z"
}
```

---

## Códigos de Erro

| Código | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 201 | Criado com sucesso |
| 400 | Requisição inválida |
| 401 | Não autorizado (token inválido ou ausente) |
| 403 | Proibido (usuário não tem permissão) |
| 404 | Não encontrado |
| 409 | Conflito (email já cadastrado) |
| 429 | Muitas requisições (rate limit) |
| 500 | Erro interno do servidor |

---

## Tipos de Usuário

| Tipo | Descrição |
|------|-----------|
| `RESPONSAVEL` | Pai/Mãe/Responsável pela criança |
| `MOTORISTA` | Motorista da van escolar |
| `EMPRESA` | Empresa de transporte escolar |

---

## Tipos de Notificação

| Tipo | Descrição |
|------|-----------|
| `MOTORISTA_CHEGADA` | Motorista está chegando para buscar |
| `ENTREGA` | Criança foi entregue |
| `PRESENCA` | Confirmação de presença |
| `AUSENCIA` | Ausência justificada |
| `IMPREVISTO` | Imprevisto de rota/atraso |
| `PAGAMENTO` | Notificação de pagamento |
| `NOVA_VIAGEM` | Nova viagem agendada |
| `CANCELAMENTO` | Viagem cancelada |

---

## Swagger UI Interativa

Acesse a documentação interativa em:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`
- **OpenAPI JSON:** `http://localhost:8000/openapi.json`

---

## Exemplo Completo - Fluxo de Uso

```python
import requests

BASE_URL = "http://localhost:8000/api"

# 1. Registrar responsável
response = requests.post(f"{BASE_URL}/auth/register/responsavel", json={
    "email": "mae@email.com",
    "senha": "senha123",
    "nome": "Maria Silva",
    "cpf": "123.456.789-00",
    "telefone": "(11) 98765-4321"
})
print(response.json())

# 2. Login
response = requests.post(f"{BASE_URL}/auth/login", json={
    "email": "mae@email.com",
    "senha": "senha123"
})
token = response.json()["token"]
print(f"Token: {token}")

# 3. Cadastrar criança
headers = {"Authorization": f"Bearer {token}"}
response = requests.post(f"{BASE_URL}/responsaveis/resp123/criancas", 
    headers=headers,
    json={
        "nome": "Pedro Silva",
        "data_nascimento": "2015-05-20",
        "escola": "Escola Municipal",
        "serie": "5º ano"
    })
print(response.json())

# 4. Listar notificações
response = requests.get(f"{BASE_URL}/usuarios/usuario123/notificacoes", 
    headers=headers)
print(response.json())
```

---

## Suporte

Para dúvidas ou problemas, entre em contato com a equipe de desenvolvimento.
