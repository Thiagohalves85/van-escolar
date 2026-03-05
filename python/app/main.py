"""
Van Escolar API - Aplicação Principal FastAPI

API de gerenciamento de transporte escolar desenvolvida em Python com FastAPI e SQLAlchemy.

Endpoints principais:
    - /health: Health check da aplicação
    - /api/auth/*: Rotas de autenticação (login, registro, refresh token)
    - /api/responsaveis/*: Rotas para responsáveis (crianças, cancelamentos)
    - /api/motoristas/*: Rotas para motoristas (notificações de busca/entrega)
    - /api/empresas/*: Rotas para empresas (gestão de vans, motoristas)
    - /api/usuarios/*: Rotas gerais de usuário (notificações)

Documentação:
    - Swagger UI: /docs
    - ReDoc: /redoc
    - OpenAPI JSON: /openapi.json

Exemplo de uso:
    ```python
    import requests
    
    # Health check
    response = requests.get("http://localhost:8080/health")
    
    # Registro
    response = requests.post("http://localhost:8080/api/auth/register", json={
        "email": "user@email.com",
        "senha": "senha123",
        "tipo_usuario": "RESPONSAVEL"
    })
    
    # Login
    response = requests.post("http://localhost:8080/api/auth/login", json={
        "email": "user@email.com",
        "senha": "senha123"
    })
    token = response.json()["token"]
    ```
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from contextlib import asynccontextmanager
import logging
import traceback

from app.config.settings import get_settings
from app.database.connection import SessionLocal
from app.database.migrations import run_migrations
from app.routes import auth_routes, responsavel_routes, motorista_routes, empresa_routes, usuario_routes

# Configurar segurança HTTP Bearer
security = HTTPBearer()

# Configurar logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerenciador de ciclo de vida da aplicação."""
    # Startup
    logger.info("Executando migrations...")
    db = SessionLocal()
    try:
        settings = get_settings()
        is_sqlite = settings.db_driver == "sqlite"
        run_migrations(db, is_sqlite)
        logger.info("Migrations executadas com sucesso")
    except Exception as e:
        logger.error(f"Erro nas migrations: {e}")
        logger.error(traceback.format_exc())
        raise
    finally:
        db.close()
    
    logger.info(f"Servidor iniciado na porta {get_settings().app_port}")
    
    yield
    
    # Shutdown
    logger.info("Desligando servidor...")


# Criar aplicação FastAPI
settings = get_settings()

app = FastAPI(
    title="🚌 Van Escolar API",
    description="""
## API de Gerenciamento de Transporte Escolar

Esta API fornece endpoints para gerenciamento de transporte escolar, incluindo:

### Funcionalidades
- **Autenticação e Autorização**: Login, registro e gerenciamento de tokens JWT
- **Responsáveis**: Cadastro de responsáveis e crianças
- **Motoristas**: Notificações de busca e entrega
- **Empresas**: Gestão de vans e motoristas
- **Notificações**: Notificações push via Firebase Cloud Messaging

### Tipos de Usuário
- **RESPONSAVEL**: Pai/Mãe/Responsável pela criança
- **MOTORISTA**: Motorista da van escolar
- **EMPRESA**: Empresa de transporte escolar

### 🔐 Como Autenticar no Swagger

1. Faça login usando o endpoint `POST /api/auth/login`
2. Copie o `token` da resposta
3. Clique no botão **"Authorize"** no topo desta página (ícone de cadeado)
4. Em "Value", cole apenas o token JWT (sem "Bearer ")
   - Exemplo: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
5. Clique em **"Authorize"**
6. Agora você pode testar todos os endpoints protegidos!

### Links Úteis
- [Documentação Swagger](/docs)
- [Documentação ReDoc](/redoc)
- [Especificação OpenAPI](/openapi.json)
    """,
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    openapi_tags=[
        {
            "name": "🔐 Autenticação",
            "description": "Endpoints para registro, login e gerenciamento de tokens JWT."
        },
        {
            "name": "👨‍👩‍👧‍👦 Responsável",
            "description": "Endpoints para responsáveis gerenciarem crianças e cancelamentos de transporte."
        },
        {
            "name": "🚐 Motorista",
            "description": "Endpoints para motoristas enviarem notificações de busca, entrega e imprevistos."
        },
        {
            "name": "🏢 Empresa",
            "description": "Endpoints para empresas gerenciarem vans, motoristas e crianças."
        },
        {
            "name": "🔔 Notificações",
            "description": "Endpoints para listagem e gerenciamento de notificações dos usuários."
        },
        {
            "name": "🔔 Notificações Firebase",
            "description": "Endpoints para registro de tokens FCM e envio de notificações push."
        }
    ]
)

# Configurar esquema de segurança Bearer JWT global
# O esquema de segurança será adicionado automaticamente pelo FastAPI
# quando os endpoints usarem Depends(get_current_user)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar origens permitidas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint (público)
@app.get("/health")
async def health_check():
    """Endpoint de verificação de saúde."""
    from datetime import datetime
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


# Incluir rotas
# Rotas públicas de autenticação
app.include_router(auth_routes.router, prefix="/api")

# Rotas protegidas - autenticação aplicada nos routers específicos
app.include_router(responsavel_routes.router, prefix="/api")
app.include_router(motorista_routes.router, prefix="/api")
app.include_router(empresa_routes.router, prefix="/api")
app.include_router(usuario_routes.router, prefix="/api")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.app_port,
        reload=True
    )
