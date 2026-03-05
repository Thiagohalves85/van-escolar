# 🔐 Guia de Autenticação no Swagger

## Como Autenticar no Swagger UI

A API Van Escolar agora possui autenticação JWT integrada diretamente na documentação Swagger!

### Passo a Passo

#### 1️⃣ Faça Login

1. Acesse: http://localhost:8000/docs
2. Encontre o endpoint **`POST /api/auth/login`**
3. Clique em **"Try it out"**
4. Preencha o corpo da requisição:
```json
{
  "email": "seu@email.com",
  "senha": "sua-senha"
}
```
5. Clique em **"Execute"**
6. Copie o valor do campo **`token`** da resposta

#### 2️⃣ Autorize no Swagger

1. No topo da página Swagger, clique no botão **"Authorize"** (ícone de cadeado 🔒)
2. Uma janela abrirá com o campo **`HTTPBearer`**
3. Cole o token JWT (apenas o token, sem "Bearer ")
   - ✅ Correto: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOi...`
   - ❌ Errado: `Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
4. Clique em **"Authorize"**
5. Clique em **"Close"**

#### 3️⃣ Teste Endpoints Protegidos

Agora você pode testar qualquer endpoint protegido! Todos eles já incluirão automaticamente o token JWT no header.

Exemplo:
- `GET /api/auth/me` - Ver seu perfil
- `GET /api/responsaveis/{id}/criancas` - Listar crianças
- `POST /api/motoristas/{id}/notificacoes/busca` - Notificar busca

---

## 🎯 Fluxo Completo de Exemplo

### Registro → Login → Uso

```bash
# 1. Registrar usuário
curl -X POST http://localhost:8000/api/auth/register/responsavel \
  -H "Content-Type: application/json" \
  -d '{
    "email": "mae@email.com",
    "senha": "senha123",
    "nome": "Maria Silva",
    "cpf": "123.456.789-00",
    "telefone": "(11) 98765-4321"
  }'

# 2. Fazer login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "mae@email.com",
    "senha": "senha123"
  }'

# Resposta:
# {
#   "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
#   "refresh_token": "...",
#   "expires_in": 3600,
#   "usuario_id": "abc123",
#   "tipo_usuario": "RESPONSAVEL"
# }

# 3. Usar token em endpoint protegido
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

---

## 🔒 Segurança

### Tipos de Autenticação

| Endpoint | Autenticação |
|----------|-------------|
| `/api/auth/register*` | ❌ Público |
| `/api/auth/login` | ❌ Público |
| `/api/auth/refresh` | ❌ Público |
| `/api/auth/me` | ✅ Requer Token |
| `/api/responsaveis/*` | ✅ Requer Token (RESPONSAVEL) |
| `/api/motoristas/*` | ✅ Requer Token (MOTORISTA) |
| `/api/empresas/*` | ✅ Requer Token (EMPRESA) |
| `/api/usuarios/*` | ✅ Requer Token |
| `/api/notificacoes/*` | ✅ Requer Token |

### Token Expirado?

O token JWT expira após **1 hora** (3600 segundos).

Para renovar:
1. Use o endpoint `POST /api/auth/refresh` com seu `refresh_token`
2. Ou faça login novamente

---

## 📱 Swagger UI Features

### Botões Úteis

| Botão | Função |
|-------|--------|
| 🔒 **Authorize** | Abre janela para colar o token JWT |
| **Try it out** | Permite testar o endpoint |
| **Execute** | Executa a requisição |
| **Clear** | Limpa os campos do formulário |

### Visualização de Respostas

- **Código 200/201**: Sucesso (verde)
- **Código 400/401/403/404**: Erro do cliente (vermelho/laranja)
- **Código 500**: Erro do servidor (vermelho)

---

## 🐛 Problemas Comuns

### "Unauthorized" ou "Token inválido"

**Causas:**
- Token expirado
- Token copiado incorretamente
- Esqueceu de clicar em "Authorize"

**Solução:**
1. Faça login novamente
2. Copie o token completo
3. Clique em "Authorize" e cole o token
4. Tente novamente

### "Acesso negado para o seu perfil" (403)

**Causa:** Você está usando um token de um tipo de usuário diferente do exigido.

**Solução:** Faça login com um usuário do tipo correto:
- `RESPONSAVEL` para endpoints de responsável
- `MOTORISTA` para endpoints de motorista
- `EMPRESA` para endpoints de empresa

---

## 📖 Mais Informações

- **Documentação Completa**: [SWAGGER_API.md](./SWAGGER_API.md)
- **Guia Rápido**: [API_README.md](./API_README.md)
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

**Dica:** Mantenha o Swagger aberto enquanto desenvolve! É muito mais fácil do que usar cURL ou Postman. 🚀
