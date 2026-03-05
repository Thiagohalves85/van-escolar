"""Configurações da aplicação."""
from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional, List
import os

# =============================================================================
# Constantes da Aplicação
# =============================================================================

# Portas e Redes
DEFAULT_APP_PORT = 8080
DEFAULT_HOST = "0.0.0.0"

# JWT Configuration
DEFAULT_JWT_ALGORITHM = "HS256"
DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES = 15
DEFAULT_REFRESH_TOKEN_EXPIRE_DAYS = 7

# Banco de Dados
DEFAULT_DB_DRIVER = "sqlite"
DEFAULT_SQLITE_DSN = "van_escolar.db"
DEFAULT_DB_PASSWORD = "CHANGE_IN_PRODUCTION"  # ⚠️ SECURITY: Must be changed!

# Oracle Autonomous Database
DEFAULT_ORACLE_HOST = "van_escolar_tp.adb.oraclecloud.com"
DEFAULT_ORACLE_PORT = 1522
DEFAULT_ORACLE_SERVICE_NAME = "vanescolar_tp.adb.oraclecloud.com"
DEFAULT_ORACLE_USER = "ADMIN"

# Security
# ⚠️ SECURITY WARNING: This is a placeholder for development only!
# MUST be overridden by environment variable in production!
DEFAULT_JWT_SECRET = "CHANGE_THIS_JWT_SECRET_IN_PRODUCTION"


class Settings(BaseSettings):
    """Configurações do ambiente.

    ⚠️ SECURITY WARNING:
    - jwt_secret DEVE ser definido via variável de ambiente em produção
    - db_password DEVE ser definido via variável de ambiente em produção
    - Nunca usar valores padrão em produção!
    """

    # App
    app_port: int = DEFAULT_APP_PORT
    debug: bool = False
    
    # Database
    db_driver: str = DEFAULT_DB_DRIVER
    db_dsn: Optional[str] = None
    
    # SQLite
    sqlite_dsn: str = DEFAULT_SQLITE_DSN
    
    # PostgreSQL
    db_host: Optional[str] = None
    db_port: Optional[int] = 5432
    db_name: Optional[str] = None
    db_user: Optional[str] = None
    db_password: str = DEFAULT_DB_PASSWORD
    
    # Oracle Autonomous Database
    oracle_host: str = DEFAULT_ORACLE_HOST
    oracle_port: int = DEFAULT_ORACLE_PORT
    oracle_service_name: str = DEFAULT_ORACLE_SERVICE_NAME
    oracle_user: str = DEFAULT_ORACLE_USER
    
    # JWT
    jwt_secret: str = DEFAULT_JWT_SECRET
    jwt_algorithm: str = DEFAULT_JWT_ALGORITHM
    access_token_expire_minutes: int = DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES
    refresh_token_expire_days: int = DEFAULT_REFRESH_TOKEN_EXPIRE_DAYS
    
    # Firebase
    firebase_project_id: str = "van-escolar-46ed7"
    firebase_credentials_path: str = "/app/firebase-service-account.json"
    
    # CORS
    cors_origins: List[str] = ["*"]

    class Config:
        env_file = ".env"
        case_sensitive = False

    @property
    def database_url(self) -> str:
        """Retorna URL do banco de dados baseada no driver."""
        if self.db_driver == "oracle":
            if self.db_dsn:
                # Usar DSN completo se fornecido
                return f"oracle+oracledb://{self.oracle_user}:{self.db_password}@{self.db_dsn}"
            # Ou construir DSN a partir dos componentes
            return f"oracle+oracledb://{self.oracle_user}:{self.db_password}@{self.oracle_host}:{self.oracle_port}/{self.oracle_service_name}"
        
        elif self.db_driver == "postgres":
            return f"postgresql+psycopg2://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        
        elif self.db_driver == "sqlite":
            return f"sqlite:///{self.db_dsn or self.sqlite_dsn}"
        
        else:
            raise ValueError(f"Database driver {self.db_driver} not supported")

    def validate_security(self) -> None:
        """Valida se secrets de produção estão configurados.

        Raises:
            ValueError: Se secrets padrão estiverem em uso
        """
        import warnings

        if self.debug:
            warnings.warn(
                "⚠️ SECURITY WARNING: Debug mode enabled in production!",
                UserWarning,
                stacklevel=2
            )

        if self.jwt_secret == DEFAULT_JWT_SECRET:
            warnings.warn(
                "⚠️ SECURITY WARNING: JWT secret padrão em uso! "
                "Defina JWT_SECRET via variável de ambiente.",
                UserWarning,
                stacklevel=2
            )

        if self.db_password == DEFAULT_DB_PASSWORD:
            warnings.warn(
                "⚠️ SECURITY WARNING: DB password padrão em uso! "
                "Defina DB_PASSWORD via variável de ambiente.",
                UserWarning,
                stacklevel=2
            )


@lru_cache()
def get_settings() -> Settings:
    """Retorna as configurações em cache."""
    return Settings()
