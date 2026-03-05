# 📚 Documentação da API Van Escolar

## Arquivos de Documentação Criados

Este diretório agora contém documentação completa para a API Van Escolar:

### 1. **SWAGGER_API.md** 
Documentação completa e detalhada de todos os endpoints da API, incluindo:
- Descrição de cada endpoint
- Exemplos de requisição (cURL)
- Exemplos de resposta de sucesso
- Exemplos de resposta de erro
- Códigos de status HTTP
- Tipos de usuário
- Tipos de notificação
- Exemplo completo de fluxo em Python

### 2. **API_README.md**
Guia rápido de início com:
- Links para documentação Swagger interativa
- Instruções para iniciar o servidor
- Exemplos de autenticação
- Tabela resumo de todos os endpoints
- Exemplo completo em Python
- Configuração de variáveis de ambiente
- Configuração do Firebase Cloud Messaging

### 3. **AUTENTICACAO_SWAGGER.md** (NOVO! 🔐)
Guia completo de autenticação no Swagger com:
- Passo a passo detalhado com screenshots
- Como usar o botão "Authorize"
- Fluxo completo: Registro → Login → Uso
- Tipos de autenticação por endpoint
- Como lidar com token expirado
- Problemas comuns e soluções

### 4. **Swagger UI Integrado** (`/docs`)
Documentação interativa integrada na própria API com:
- Teste direto dos endpoints
- **Autenticação via botão "Authorize"**
- Schema completo dos dados
- Exemplos de requisição e resposta
- **Segurança JWT configurada automaticamente**

---

## 🚀 Acesso Rápido

### Servidor Local
```bash
cd python
uvicorn app.main:app --reload --port 8000
```

### Documentação
| Recurso | URL |
|---------|-----|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| OpenAPI JSON | http://localhost:8000/openapi.json |

---

## 🔐 Autenticação Simplificada no Swagger

Agora a autenticação no Swagger está muito mais fácil!

### Como Usar:

1. **Acesse o Swagger**: http://localhost:8000/docs

2. **Faça login**:
   - Endpoint: `POST /api/auth/login`
   - Clique em "Try it out"
   - Preencha email e senha
   - Clique em "Execute"
   - **Copie o `token` da resposta**

3. **Clique em "Authorize"** (botão no topo com ícone de cadeado 🔒)

4. **Cole o token** no campo `HTTPBearer` (apenas o token, sem "Bearer ")

5. **Clique em "Authorize"** novamente

6. **Pronto!** Agora todos os endpoints protegidos usarão automaticamente seu token!

### Vantagens:
- ✅ Não precisa adicionar manualmente o header em cada requisição
- ✅ Token aplicado automaticamente em todos os endpoints
- ✅ Interface visual fácil de usar
- ✅ Ideal para testes e desenvolvimento

---

## 📋 Resumo dos Endpoints

### 🔐 Autenticação (7 endpoints)
- `POST /api/auth/register` - Registrar usuário
- `POST /api/auth/register/empresa` - Registrar empresa
- `POST /api/auth/register/responsavel` - Registrar responsável
- `POST /api/auth/register/motorista` - Registrar motorista
- `POST /api/auth/login` - Login
- `POST /api/auth/refresh` - Refresh token
- `GET /api/auth/me` - Perfil do usuário

### 👨‍👩‍👧‍👦 Responsável (5 endpoints)
- `POST /api/responsaveis/` - Cadastrar responsável
- `POST /api/responsaveis/{id}/criancas` - Cadastrar criança
- `GET /api/responsaveis/{id}/criancas` - Listar crianças
- `POST /api/responsaveis/{id}/criancas/{id}/cancelar-dia` - Cancelar dia
- `GET /api/responsaveis/{id}/criancas/{id}/van` - Ver van

### 🚐 Motorista (4 endpoints)
- `GET /api/motoristas/{id}/van/criancas?van_id={id}` - Listar crianças
- `POST /api/motoristas/{id}/notificacoes/busca` - Notificar busca
- `POST /api/motoristas/{id}/notificacoes/entrega` - Notificar entrega
- `POST /api/motoristas/{id}/notificacoes/imprevisto` - Notificar imprevisto

### 🏢 Empresa (5 endpoints)
- `POST /api/empresas/{id}/vans` - Cadastrar van
- `POST /api/empresas/{id}/vans/{id}/motorista` - Vincular motorista
- `POST /api/empresas/{id}/vans/{id}/criancas` - Vincular criança
- `GET /api/empresas/{id}/vans` - Listar vans
- `GET /api/empresas/{id}/criancas/sem-van` - Crianças sem van

### 🔔 Notificações (4 endpoints)
- `GET /api/usuarios/{id}/notificacoes` - Listar notificações
- `POST /api/usuarios/{id}/notificacoes/{id}/ler` - Marcar como lida
- `POST /api/notificacoes/register-fcm-token` - Registrar token FCM
- `POST /api/notificacoes/send-test?token={token}` - Enviar teste

**Total: 25 endpoints documentados**

---

## 🔧 Melhorias Realizadas no Código

### Arquivos Atualizados

1. **`app/main.py`**
   - Adicionada descrição detalhada no OpenAPI
   - Adicionadas tags com emojis e descrições
   - Configurado docs_url e redoc_url

2. **`app/routes/auth_routes.py`**
   - Adicionadas descrições detalhadas em cada endpoint
   - Adicionados exemplos de resposta (200, 201, 400, 401, 404, 409)
   - Adicionadas tags com emojis

3. **`app/routes/responsavel_routes.py`**
   - Adicionadas descrições detalhadas em cada endpoint
   - Adicionados exemplos de resposta
   - Adicionadas tags com emojis

4. **`app/routes/motorista_routes.py`**
   - Adicionadas descrições detalhadas em cada endpoint
   - Adicionados exemplos de resposta
   - Adicionadas tags com emojis

5. **`app/routes/empresa_routes.py`**
   - Adicionadas descrições detalhadas em cada endpoint
   - Adicionados exemplos de resposta
   - Adicionadas tags com emojis

6. **`app/routes/usuario_routes.py`**
   - Adicionadas descrições detalhadas em cada endpoint
   - Adicionados exemplos de resposta
   - Adicionadas tags com emojis

7. **`app/routes/notification_routes.py`**
   - Adicionadas descrições detalhadas em cada endpoint
   - Adicionados exemplos de resposta
   - Adicionadas tags com emojis
   - Corrigido import do get_current_user

8. **`app/schemas/notification.py`** (Novo)
   - Criado schema para notificações Firebase
   - Classes: FCMTokenRegister, NotificationCreate, NotificationResponse

---

## 📖 Como Usar a Documentação

### 1. Swagger UI (Recomendado)

1. Inicie o servidor:
```bash
cd python
uvicorn app.main:app --reload --port 8000
```

2. Acesse: http://localhost:8000/docs

3. Para testar endpoints protegidos:
   - Clique em **"Authorize"**
   - Cole seu token: `Bearer SEU_TOKEN_AQUI`
   - Clique em **"Authorize"**
   - Agora pode testar todos os endpoints!

### 2. Arquivo SWAGGER_API.md

Abra o arquivo `SWAGGER_API.md` em qualquer visualizador Markdown para:
- Ver exemplos detalhados de cada endpoint
- Copiar exemplos de cURL
- Entender estrutura de dados
- Ver códigos de erro

### 3. Arquivo API_README.md

Abra o arquivo `API_README.md` para:
- Guia rápido de início
- Tabela resumo de endpoints
- Exemplo completo em Python
- Configuração do Firebase

---

## 🎯 Próximos Passos

1. **Testar a API**
   ```bash
   cd python
   uvicorn app.main:app --reload --port 8000
   ```

2. **Acessar Swagger**
   - http://localhost:8000/docs

3. **Registrar usuário de teste**
   - Use o endpoint `POST /api/auth/register/responsavel`

4. **Fazer login**
   - Use o endpoint `POST /api/auth/login`

5. **Testar endpoints protegidos**
   - Clique em "Authorize" no Swagger
   - Cole o token recebido no login

---

## 📞 Suporte

Para dúvidas sobre a API:

1. **Documentação Swagger**: http://localhost:8000/docs
2. **Documentação Completa**: `SWAGGER_API.md`
3. **Guia Rápido**: `API_README.md`
4. **Especificação OpenAPI**: http://localhost:8000/openapi.json

---

## ✅ Checklist de Funcionalidades

- [x] Documentação Swagger interativa
- [x] Exemplos de requisição em todos os endpoints
- [x] Exemplos de resposta de sucesso
- [x] Exemplos de resposta de erro
- [x] Tags organizadas com emojis
- [x] Descrições detalhadas em cada endpoint
- [x] Schema completo de dados
- [x] Documentação em Markdown (SWAGGER_API.md)
- [x] Guia rápido (API_README.md)
- [x] **Guia de autenticação (AUTENTICACAO_SWAGGER.md)**
- [x] **Autenticação simplificada no Swagger (botão Authorize)**
- [x] **Segurança JWT configurada automaticamente**
- [x] Correção de imports e dependências
- [x] Criação de schemas faltantes
- [x] Testes de importação bem-sucedidos

---

**Documentação criada em: Março de 2026**  
**Versão da API: 1.0.0**

### 🎯 Melhorias de Autenticação

A API agora suporta autenticação simplificada no Swagger UI:

1. **Botão "Authorize"** no topo da página
2. **Token JWT aplicado automaticamente** em todos os endpoints protegidos
3. **Esquema de segurança HTTPBearer** configurado
4. **Instruções claras** na descrição da API

Para mais detalhes, consulte: **AUTENTICACAO_SWAGGER.md**
