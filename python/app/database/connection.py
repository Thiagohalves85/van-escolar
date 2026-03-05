"""Configuração de database SQLAlchemy."""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
import logging

from app.config.settings import get_settings

logger = logging.getLogger(__name__)

# =============================================================================
# Constantes de Pool de Conexão
# =============================================================================

DEFAULT_POOL_SIZE = 10
DEFAULT_MAX_OVERFLOW = 20
DEFAULT_POOL_PRE_PING = True
DEFAULT_POOL_RECYCLE = 3600  # 1 hora


settings = get_settings()

# Construir URL do banco de dados baseado no driver
if settings.db_driver == "sqlite":
    # SQLite usa ? como placeholder
    database_url = f"sqlite:///{settings.db_dsn or 'van_escolar.db'}"
    connect_args = {"check_same_thread": False}
    logger.info(f"📦 Usando SQLite: {database_url}")
    
elif settings.db_driver == "postgres":
    # Postgres usa $1 como placeholder
    database_url = settings.db_dsn
    connect_args = {}
    logger.info(f"🐘 Usando PostgreSQL")
    
elif settings.db_driver == "oracle":
    # Oracle usa :1 como placeholder
    # oracledb é o driver oficial (substituto do cx_Oracle)
    database_url = settings.database_url
    connect_args = {}
    logger.info(f"🔶 Usando Oracle Autonomous Database: {settings.oracle_host}")
    
else:
    raise ValueError(f"Driver de banco de dados não suportado: {settings.db_driver}")

# Criar engine com configurações de pool otimizadas
engine = create_engine(
    database_url,
    connect_args=connect_args,
    pool_pre_ping=DEFAULT_POOL_PRE_PING,  # Health check antes de usar conexão
    pool_size=DEFAULT_POOL_SIZE,
    max_overflow=DEFAULT_MAX_OVERFLOW,
    pool_recycle=DEFAULT_POOL_RECYCLE,  # Reciclar conexões após 1 hora
    echo=settings.debug,  # Log SQL em debug mode
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para models
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """Dependency para obter sessão do banco de dados."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Inicializar banco de dados (criar tabelas)."""
    from app.database.migrations import run_migrations
    
    db = SessionLocal()
    try:
        is_oracle = settings.db_driver == "oracle"
        run_migrations(db, is_oracle=is_oracle)
        logger.info("✅ Banco de dados inicializado com sucesso!")
    except Exception as e:
        logger.error(f"❌ Erro ao inicializar banco de dados: {e}")
        raise
    finally:
        db.close()
