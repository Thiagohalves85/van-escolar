# 🔄 Mudanças Implementadas - Login com CPF/CNPJ e Pré-cadastro

## 📋 Resumo das Alterações

Foram implementadas as seguintes funcionalidades:

1. **Login com CPF/CNPJ** - Além do email, agora é possível fazer login usando CPF ou CNPJ
2. **Pré-cadastro pela Empresa** - Empresas podem pré-cadastrar motoristas e responsáveis
3. **Senha Temporária** - Usuários pré-cadastrados usam senha "Senha@123"
4. **Troca de Senha Obrigatória** - No primeiro acesso, usuário deve trocar a senha

---

## 🗄️ Alterações no Banco de Dados

### Tabela `usuarios` - Novas Colunas

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `cpf_cnpj` | VARCHAR(20) | CPF ou CNPJ do usuário (único) |
| `primeiro_acesso` | BOOLEAN | Indica se usuário deve trocar senha no primeiro acesso |

### Migração Automática

O sistema executa automaticamente migrações para adicionar as novas colunas em bancos existentes.

---

## 🔐 Novos Endpoints de Autenticação

### 1. Login Atualizado

**POST** `/api/auth/login`

Agora aceita email, CPF ou CNPJ no campo `login`.

**Request:**
```json
{
  "login": "123.456.789-00",  // Pode ser email, CPF ou CNPJ
  "senha": "Senha@123"
}
```

**Response:**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expires_in": 3600,
  "usuario_id": "abc123def456",
  "tipo_usuario": "MOTORISTA",
  "primeiro_acesso": true
}
```

**Campo `primeiro_acesso`:**
- `true`: Usuário deve trocar a senha
- `false`: Senha já foi definida

---

### 2. Alterar Senha (Primeiro Acesso)

**POST** `/api/auth/change-password`

**Headers:**
```
Authorization: Bearer SEU_TOKEN_AQUI
```

**Request:**
```json
{
  "senha_atual": "Senha@123",
  "nova_senha": "MinhaNovaSenha123",
  "confirmar_senha": "MinhaNovaSenha123"
}
```

**Response (200 OK):**
```json
{
  "message": "Senha alterada com sucesso. Faça login com suas novas credenciais."
}
```

**Regras:**
- Nova senha deve ter no mínimo 8 caracteres
- `nova_senha` e `confirmar_senha` devem ser iguais
- `senha_atual` deve ser válida

---

### 3. Pré-cadastro de Motorista

**POST** `/api/auth/empresa/{empresa_id}/pre-cadastro/motorista`

**Headers:**
```
Authorization: Bearer TOKEN_DA_EMPRESA
```

**Request:**
```json
{
  "nome": "João Silva",
  "cpf": "123.456.789-00",
  "cnh": "12345678900",
  "telefone": "(11) 98765-4321",
  "email": "joao@email.com"  // Opcional
}
```

**Response (201 Created):**
```json
{
  "message": "Motorista pré-cadastrado com sucesso",
  "usuario_id": "abc123def456",
  "login_temporario": "123.456.789-00",
  "senha_temporaria": "Senha@123"
}
```

**Observações:**
- CPF deve ser único
- Senha temporária é sempre "Senha@123"
- Motorista poderá fazer login com CPF e senha temporária

---

### 4. Pré-cadastro de Responsável

**POST** `/api/auth/empresa/{empresa_id}/pre-cadastro/responsavel`

**Headers:**
```
Authorization: Bearer TOKEN_DA_EMPRESA
```

**Request:**
```json
{
  "nome": "Maria Santos",
  "cpf": "987.654.321-00",
  "telefone": "(11) 91234-5678",
  "email": "maria@email.com"  // Opcional
}
```

**Response (201 Created):**
```json
{
  "message": "Responsável pré-cadastrado com sucesso",
  "usuario_id": "xyz789abc456",
  "login_temporario": "987.654.321-00",
  "senha_temporaria": "Senha@123"
}
```

---

## 📱 Fluxo de Uso

### Fluxo 1: Empresa faz pré-cadastro de Motorista

```
1. Empresa faz login
   POST /api/auth/login
   {
     "login": "empresa@transporte.com",
     "senha": "senha-empresa"
   }

2. Empresa pré-cadastra motorista
   POST /api/auth/empresa/{empresa_id}/pre-cadastro/motorista
   {
     "nome": "João Silva",
     "cpf": "123.456.789-00",
     "cnh": "12345678900",
     "telefone": "(11) 98765-4321"
   }

   Resposta:
   {
     "login_temporario": "123.456.789-00",
     "senha_temporaria": "Senha@123"
   }

3. Empresa entrega credenciais ao motorista

4. Motorista faz login pela primeira vez
   POST /api/auth/login
   {
     "login": "123.456.789-00",
     "senha": "Senha@123"
   }

   Resposta:
   {
     "primeiro_acesso": true
   }

5. Motorista troca a senha
   POST /api/auth/change-password
   Headers: Authorization: Bearer TOKEN
   {
     "senha_atual": "Senha@123",
     "nova_senha": "MinhaSenhaForte123",
     "confirmar_senha": "MinhaSenhaForte123"
   }

6. Motorista faz login com nova senha
   POST /api/auth/login
   {
     "login": "123.456.789-00",
     "senha": "MinhaSenhaForte123"
   }
```

---

### Fluxo 2: Login com CPF (usuário já cadastrado)

```
1. Usuário faz login com CPF
   POST /api/auth/login
   {
     "login": "123.456.789-00",  // CPF
     "senha": "minha-senha"
   }

2. Sistema retorna tokens
   {
     "token": "...",
     "primeiro_acesso": false  // Já tem senha definida
   }
```

---

### Fluxo 3: Login com Email (compatibilidade)

```
1. Usuário faz login com email
   POST /api/auth/login
   {
     "login": "usuario@email.com",  // Email
     "senha": "minha-senha"
   }

2. Sistema retorna tokens
   {
     "token": "...",
     "primeiro_acesso": false
   }
```

---

## 🔧 Arquivos Alterados

### Backend (Python)

| Arquivo | Alterações |
|---------|-----------|
| `app/models/auth_models.py` | Adicionado `cpf_cnpj` e `primeiro_acesso` |
| `app/repositories/auth_repositories.py` | Novos métodos de busca e atualização |
| `app/services/auth_usecase.py` | Login com CPF/CNPJ, change_password, pre_cadastro |
| `app/schemas/auth_schemas.py` | Novos schemas para login e pré-cadastro |
| `app/routes/auth_routes.py` | Novos endpoints |
| `app/database/migrations.py` | Migração para novas colunas |

---

## 🧪 Testes Rápidos

### Testar Login com CPF

```bash
# 1. Login com CPF
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "login": "123.456.789-00",
    "senha": "Senha@123"
  }'
```

### Testar Pré-cadastro

```bash
# 1. Login da empresa
TOKEN=$(curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"login": "empresa@email.com", "senha": "senha123"}' \
  | jq -r '.token')

# 2. Pré-cadastro de motorista
curl -X POST http://localhost:8000/api/auth/empresa/EMPRESA_ID/pre-cadastro/motorista \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "nome": "João Silva",
    "cpf": "123.456.789-00",
    "cnh": "12345678900",
    "telefone": "(11) 98765-4321"
  }'
```

### Testar Troca de Senha

```bash
# 1. Login com senha temporária
TOKEN=$(curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"login": "123.456.789-00", "senha": "Senha@123"}' \
  | jq -r '.token')

# 2. Trocar senha
curl -X POST http://localhost:8000/api/auth/change-password \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "senha_atual": "Senha@123",
    "nova_senha": "NovaSenha123",
    "confirmar_senha": "NovaSenha123"
  }'
```

---

## 📖 Documentação Swagger

Acesse a documentação completa em:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

Os novos endpoints estão na seção **🔐 Autenticação**.

---

## ⚠️ Importante

### Para Usuários Existentes

- Usuários já cadastrados continuam funcionando normalmente
- Login com email continua disponível
- Migração é automática e não quebra compatibilidade

### Para Novos Usuários

- CPF/CNPJ é opcional no registro tradicional
- CPF/CNPJ é obrigatório no pré-cadastro
- Senha temporária é "Senha@123"
- Troca de senha é obrigatória no primeiro acesso

---

## 🎯 Próximos Passos (Sugestões)

1. **Frontend Mobile:**
   - Adicionar campo CPF/CNPJ na tela de login
   - Criar tela de troca de senha para primeiro acesso
   - Mostrar mensagem informativa sobre senha temporária

2. **Frontend Web (Empresa):**
   - Criar interface de pré-cadastro de motoristas e responsáveis
   - Listar usuários pré-cadastrados
   - Reenviar credenciais temporárias

3. **Segurança:**
   - Implementar envio de senha temporária por SMS/email
   - Adicionar validação de força da senha
   - Expirar senha temporária após X dias

---

**Implementação concluída em: Março de 2026**  
**Versão da API: 1.1.0**
