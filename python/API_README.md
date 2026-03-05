# 🚌 Van Escolar API - Guia Rápido

## 📖 Documentação Swagger

A API possui documentação Swagger interativa integrada que inclui:
- Descrição detalhada de cada endpoint
- Exemplos de requisição
- Exemplos de resposta de sucesso
- Exemplos de resposta de erro
- Schema completo dos dados

### 🔗 Acessando a Documentação

Após iniciar o servidor, acesse:

| Documentação | URL |
|-------------|-----|
| **Swagger UI** | `http://localhost:8000/docs` |
| **ReDoc** | `http://localhost:8000/redoc` |
| **OpenAPI JSON** | `http://localhost:8000/openapi.json` |

---

## 🚀 Iniciando o Servidor

### Desenvolvimento
```bash
cd python
uvicorn app.main:app --reload --port 8000
```

### Produção
```bash
cd python
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

---

## 🔐 Autenticação

### 1. Registrar um Usuário

**Via Swagger UI:**
1. Acesse `http://localhost:8000/docs`
2. Encontre o endpoint `POST /api/auth/register`
3. Clique em "Try it out"
4. Preencha o corpo da requisição:
```json
{
  "email": "responsavel@email.com",
  "senha": "senha123",
  "tipo_usuario": "RESPONSAVEL"
}
```
5. Clique em "Execute"

**Via cURL:**
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "responsavel@email.com",
    "senha": "senha123",
    "tipo_usuario": "RESPONSAVEL"
  }'
```

### 2. Fazer Login

**Via Swagger UI:**
1. Encontre o endpoint `POST /api/auth/login`
2. Clique em "Try it out"
3. Preencha:
```json
{
  "email": "responsavel@email.com",
  "senha": "senha123"
}
```
4. Clique em "Execute"
5. Copie o `token` da resposta

**Via cURL:**
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "responsavel@email.com",
    "senha": "senha123"
  }'
```

### 3. Usar Token em Endpoints Protegidos

**No Swagger UI:**
1. Clique no botão **"Authorize"** no topo da página
2. Cole o token no formato: `Bearer SEU_TOKEN_AQUI`
3. Clique em "Authorize"
4. Agora você pode testar todos os endpoints protegidos

**Via cURL:**
```bash
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

---

## 📋 Endpoints Disponíveis

### 🔐 Autenticação
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/auth/register` | Registrar usuário |
| POST | `/api/auth/register/empresa` | Registrar empresa |
| POST | `/api/auth/register/responsavel` | Registrar responsável |
| POST | `/api/auth/register/motorista` | Registrar motorista |
| POST | `/api/auth/login` | Login |
| POST | `/api/auth/refresh` | Refresh token |
| GET | `/api/auth/me` | Perfil do usuário |

### 👨‍👩‍👧‍👦 Responsável
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/responsaveis/` | Cadastrar responsável |
| POST | `/api/responsaveis/{id}/criancas` | Cadastrar criança |
| GET | `/api/responsaveis/{id}/criancas` | Listar crianças |
| POST | `/api/responsaveis/{id}/criancas/{id}/cancelar-dia` | Cancelar dia |
| GET | `/api/responsaveis/{id}/criancas/{id}/van` | Ver van |

### 🚐 Motorista
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/motoristas/{id}/van/criancas?van_id={id}` | Listar crianças |
| POST | `/api/motoristas/{id}/notificacoes/busca` | Notificar busca |
| POST | `/api/motoristas/{id}/notificacoes/entrega` | Notificar entrega |
| POST | `/api/motoristas/{id}/notificacoes/imprevisto` | Notificar imprevisto |

### 🏢 Empresa
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/empresas/{id}/vans` | Cadastrar van |
| POST | `/api/empresas/{id}/vans/{id}/motorista` | Vincular motorista |
| POST | `/api/empresas/{id}/vans/{id}/criancas` | Vincular criança |
| GET | `/api/empresas/{id}/vans` | Listar vans |
| GET | `/api/empresas/{id}/criancas/sem-van` | Crianças sem van |

### 🔔 Notificações
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/usuarios/{id}/notificacoes` | Listar notificações |
| POST | `/api/usuarios/{id}/notificacoes/{id}/ler` | Marcar como lida |
| POST | `/api/notificacoes/register-fcm-token` | Registrar token FCM |
| POST | `/api/notificacoes/send-test?token={token}` | Enviar teste |

---

## 🔍 Códigos de Status HTTP

| Código | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 201 | Criado com sucesso |
| 400 | Requisição inválida |
| 401 | Não autorizado |
| 403 | Proibido |
| 404 | Não encontrado |
| 409 | Conflito (email já cadastrado) |
| 429 | Muitas requisições (Rate Limit) |
| 500 | Erro interno do servidor |

---

## 🧪 Exemplo Completo em Python

```python
import requests

BASE_URL = "http://localhost:8000/api"

# 1. Registrar responsável
print("=== Registrando Responsável ===")
response = requests.post(f"{BASE_URL}/auth/register/responsavel", json={
    "email": "mae@email.com",
    "senha": "senha123",
    "nome": "Maria Silva",
    "cpf": "123.456.789-00",
    "telefone": "(11) 98765-4321"
})
print(response.json())

# 2. Login
print("\n=== Fazendo Login ===")
response = requests.post(f"{BASE_URL}/auth/login", json={
    "email": "mae@email.com",
    "senha": "senha123"
})
token = response.json()["token"]
print(f"Token: {token}")

# 3. Configurar headers
headers = {"Authorization": f"Bearer {token}"}

# 4. Obter perfil do usuário
print("\n=== Obtendo Perfil ===")
response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
print(response.json())
usuario_id = response.json()["responsavel_id"]

# 5. Cadastrar criança
print("\n=== Cadastrando Criança ===")
response = requests.post(
    f"{BASE_URL}/responsaveis/{usuario_id}/criancas",
    headers=headers,
    json={
        "nome": "Pedro Silva",
        "data_nascimento": "2015-05-20",
        "escola": "Escola Municipal",
        "serie": "5º ano"
    }
)
print(response.json())
crianca_id = response.json()["id"]

# 6. Listar crianças
print("\n=== Listando Crianças ===")
response = requests.get(
    f"{BASE_URL}/responsaveis/{usuario_id}/criancas",
    headers=headers
)
print(response.json())

# 7. Listar notificações
print("\n=== Listando Notificações ===")
response = requests.get(
    f"{BASE_URL}/usuarios/{usuario_id}/notificacoes",
    headers=headers
)
print(response.json())

# 8. Cancelar dia de transporte
print("\n=== Cancelando Dia ===")
response = requests.post(
    f"{BASE_URL}/responsaveis/{usuario_id}/criancas/{crianca_id}/cancelar-dia",
    headers=headers,
    json={
        "data": "2024-01-20",
        "motorista_id": "motorista456"
    }
)
print(response.json())
```

---

## 📦 Documentação Completa

Para documentação completa com todos os exemplos de requisição e resposta, consulte:
- [SWAGGER_API.md](./SWAGGER_API.md) - Documentação completa em Markdown

---

## ⚙️ Configuração

### Variáveis de Ambiente

Copie o arquivo `.env.example` para `.env`:
```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:
```env
APP_PORT=8000
DB_DRIVER=sqlite
DB_DSN=van_escolar.db
JWT_SECRET=sua-chave-secreta-aqui
```

### Firebase Cloud Messaging

Para habilitar notificações push:

1. Acesse [Firebase Console](https://console.firebase.google.com/)
2. Selecione seu projeto
3. Vá em **Project Settings** → **Service accounts**
4. Clique em **Generate new private key**
5. Salve o arquivo como `firebase-service-account.json` na pasta `python/`

---

## 🆘 Suporte

Para dúvidas ou problemas:
1. Consulte a documentação Swagger em `/docs`
2. Verifique os logs do servidor
3. Confira o arquivo `SWAGGER_API.md` para exemplos detalhados
