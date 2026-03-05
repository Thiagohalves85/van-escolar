"""
Constantes para testes da API Van Escolar.

Este módulo contém constantes utilizadas nos testes para evitar
magic numbers e magic strings, melhorando a manutenibilidade do código.

Exemplo de uso:
    >>> from tests.constants import HTTPStatus, TestCredentials
    >>> assert response.status_code == HTTPStatus.OK
"""

# =============================================================================
# HTTP Status Codes
# =============================================================================


class HTTPStatus:
    """Códigos de status HTTP mais utilizados."""
    
    # 2xx - Success
    OK = 200
    CREATED = 201
    ACCEPTED = 202
    NO_CONTENT = 204
    
    # 3xx - Redirection
    MOVED_PERMANENTLY = 301
    FOUND = 302
    SEE_OTHER = 303
    NOT_MODIFIED = 304
    
    # 4xx - Client Error
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    METHOD_NOT_ALLOWED = 405
    CONFLICT = 409
    UNPROCESSABLE_ENTITY = 422
    TOO_MANY_REQUESTS = 429
    
    # 5xx - Server Error
    INTERNAL_SERVER_ERROR = 500
    BAD_GATEWAY = 502
    SERVICE_UNAVAILABLE = 503
    GATEWAY_TIMEOUT = 504


# =============================================================================
# Test Credentials
# =============================================================================


class TestCredentials:
    """Credenciais de teste para autenticação.
    
    Nota: Estas são credenciais fictícias apenas para testes.
    Nunca usar em produção!
    """

    EMAIL = "test@example.com"
    PASSWORD = "test-password-123"  # Test password only - not for production
    EMAIL_RESPONSAVEL = "responsavel@example.com"
    EMAIL_MOTORISTA = "motorista@example.com"
    EMAIL_EMPRESA = "empresa@example.com"


# =============================================================================
# Test Data
# =============================================================================


class CriancaData:
    """Dados de teste para criança."""
    
    NOME = "Criança Teste"
    DATA_NASCIMENTO = "2015-05-15"
    ESCOLA = "Escola Teste"
    SERIE = "5o Ano"


class VanData:
    """Dados de teste para van."""
    
    PLACA = "ABC-1234"
    MODELO = "Renault Master"
    COR = "Branca"
    CAPACIDADE = 16


class MotoristaData:
    """Dados de teste para motorista."""
    
    NOME = "Motorista Teste"
    CPF = "12345678900"
    CNH = "1234567890"
    TELEFONE = "11999999999"


class EmpresaData:
    """Dados de teste para empresa."""
    
    NOME = "Empresa Teste"
    CNPJ = "12345678000199"
    TELEFONE = "11999999998"


# =============================================================================
# Database Configuration
# =============================================================================


class DatabaseConfig:
    """Configurações de banco de dados para testes."""
    
    SQLITE_IN_MEMORY = "sqlite:///:memory:"
    CHECK_SAME_THREAD = False


# =============================================================================
# JWT Configuration
# =============================================================================


class JWTConfig:
    """Configurações JWT para testes."""
    
    SECRET = "test-secret-key-for-testing-only"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 15
    REFRESH_TOKEN_EXPIRE_DAYS = 7


# =============================================================================
# API Configuration
# =============================================================================


class APIConfig:
    """Configurações da API para testes."""
    
    HOST = "0.0.0.0"
    PORT = 8080
    BASE_PATH = "/api"
    HEALTH_PATH = "/health"
    DOCS_PATH = "/docs"


# =============================================================================
# Timeouts
# =============================================================================


class Timeouts:
    """Timeouts para testes."""
    
    REQUEST = 10  # segundos
    DB_CONNECTION = 5  # segundos
    STARTUP = 30  # segundos


# =============================================================================
# Messages
# =============================================================================


class Messages:
    """Mensagens de resposta da API."""
    
    USER_REGISTERED = "Usuário registrado com sucesso"
    BUSCA_ENVIADA = "Notificação de busca enviada com sucesso"
    ENTREGA_ENVIADA = "Notificação de entrega enviada com sucesso"
    IMPREVISTO_ENVIADO = "Notificação de imprevisto enviada com sucesso"
    CANCELAMENTO_REGISTRADO = "Cancelamento registrado e notificado com sucesso"
    MOTORISTA_VINCULADO = "Motorista vinculado à Van com sucesso"
    CRIANCA_VINCULADA = "Criança vinculada à Van com sucesso"
