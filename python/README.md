# Van Escolar API - Python/FastAPI

API de gerenciamento de transporte escolar desenvolvida em Python com FastAPI e SQLAlchemy.

## 🚀 Instalação

### Pré-requisitos
- Python 3.11+
- pip

### Passos

1. **Instale as dependências:**
```bash
cd python
pip install -r requirements.txt
```

2. **Configure as variáveis de ambiente:**
```bash
cp .env.example .env
```

Edite o `.env` conforme necessário:
```env
APP_PORT=8080
DB_DRIVER=sqlite  # ou postgres
DB_DSN=van_escolar.db
JWT_SECRET=sua-chave-secreta-muito-segura
```

3. **Execute a API:**
```bash
# Na raiz da pasta python
python -m app.main

# Ou usando uvicorn diretamente
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

## 📚 Estrutura do Projeto

```
python/
├── app/
│   ├── config/          # Configurações da aplicação
│   ├── database/        # Conexão e migrations do banco de dados
│   ├── models/          # Models SQLAlchemy
│   ├── repositories/    # Repositórios (acesso a dados)
│   ├── routes/          # Rotas FastAPI (handlers)
│   ├── schemas/         # Schemas Pydantic (validação)
│   ├── services/        # Services (regras de negócio/use cases)
│   └── main.py          # Ponto de entrada da aplicação
├── requirements.txt     # Dependências Python
└── .env.example        # Exemplo de variáveis de ambiente
```

## 🔗 Endpoints da API

### Autenticação

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/auth/register` | Registrar usuário |
| POST | `/api/auth/register/empresa` | Registrar empresa |
| POST | `/api/auth/register/responsavel` | Registrar responsável |
| POST | `/api/auth/register/motorista` | Registrar motorista |
| POST | `/api/auth/login` | Login |
| POST | `/api/auth/refresh` | Renovar token |
| GET | `/api/auth/me` | Obter perfil do usuário |

### Responsável

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/responsaveis/{id}/criancas` | Cadastrar criança |
| GET | `/api/responsaveis/{id}/criancas` | Listar crianças |
| GET | `/api/responsaveis/{id}/criancas/{criancaId}/van` | Obter van da criança |
| POST | `/api/responsaveis/{id}/criancas/{criancaId}/cancelar-dia` | Cancelar dia |

### Motorista

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/motoristas/{id}/van/criancas?van_id={van_id}` | Listar crianças da van |
| POST | `/api/motoristas/{id}/notificacoes/busca` | Notificar busca |
| POST | `/api/motoristas/{id}/notificacoes/entrega` | Notificar entrega |
| POST | `/api/motoristas/{id}/notificacoes/imprevisto` | Notificar imprevisto |

### Empresa

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/empresas/{id}/vans` | Cadastrar van |
| GET | `/api/empresas/{id}/vans` | Listar vans |
| POST | `/api/empresas/{id}/vans/{vanId}/motorista` | Vincular motorista |
| POST | `/api/empresas/{id}/vans/{vanId}/criancas` | Vincular criança |
| GET | `/api/empresas/{id}/criancas/sem-van` | Listar crianças sem van |

### Notificações

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/usuarios/{id}/notificacoes` | Listar notificações |
| POST | `/api/usuarios/{id}/notificacoes/{notifId}/ler` | Marcar como lida |

## 🔐 Autenticação

A API usa JWT (JSON Web Tokens) para autenticação.

### Fluxo de Login

1. Faça login para obter o token:
```bash
curl -X POST http://localhost:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "teste@email.com", "senha": "senha123"}'
```

2. Use o token nas requisições protegidas:
```bash
curl -X GET http://localhost:8080/api/responsaveis/{id}/criancas \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

## 📖 Documentação Interativa

Acesse a documentação Swagger UI em:
- http://localhost:8080/docs

Ou ReDoc em:
- http://localhost:8080/redoc

## 🧪 Testes

```bash
# Instale pytest se necessário
pip install pytest pytest-asyncio httpx

# Execute os testes
pytest
```

## 🔄 Migração do Go

Esta API Python mantém 100% de compatibilidade com:
- Mesmos endpoints
- Mesmos schemas de request/response
- Mesmo banco de dados (SQLite/PostgreSQL)
- Mesmas regras de negócio

## 📝 Diferenças da Implementação Go

| Go | Python |
|----|--------|
| Gin | FastAPI |
| GORM/sqlx | SQLAlchemy |
| bcrypt | passlib+bcrypt |
| golang-jwt/jwt | python-jose |
| godotenv | python-dotenv |

## 🚀 Deploy

### Docker

```bash
# Build da imagem
docker build -f Dockerfile.python -t van-escolar-python .

# Executar container
docker run -p 8080:8080 --env-file .env van-escolar-python
```

### Produção

1. Use PostgreSQL em vez de SQLite
2. Configure JWT_SECRET forte
3. Use HTTPS
4. Configure CORS para domínios específicos
5. Use gunicorn com uvicorn workers

```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8080
```

## 📄 Licença

Mesma licença do projeto original Go.
