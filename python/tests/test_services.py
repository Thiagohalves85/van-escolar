"""
Testes unitários para Services da API Van Escolar.

Estes testes focam nas regras de negócio implementadas nos services.
"""
import pytest
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database.connection import Base
from app.models.auth_models import Usuario, Perfil
from app.models.enums import TipoUsuario
from app.repositories.auth_repositories import (
    UsuarioRepository,
    PerfilRepository,
    RefreshTokenRepository,
)
from app.repositories.domain_repositories import (
    ResponsavelRepository,
    CriancaRepository,
    VinculoResponsavelCriancaRepository,
)
from app.services.auth_usecase import AuthUseCase
from app.services.responsavel_usecase import ResponsavelUseCase
from app.config.settings import Settings
from tests.constants import JWTConfig, DatabaseConfig


# =============================================================================
# Fixtures
# =============================================================================

@pytest.fixture
def test_engine():
    """Engine de banco de dados de teste."""
    engine = create_engine(
        DatabaseConfig.SQLITE_IN_MEMORY,
        connect_args={"check_same_thread": DatabaseConfig.CHECK_SAME_THREAD}
    )
    Base.metadata.create_all(bind=engine)
    return engine


@pytest.fixture
def test_session(test_engine):
    """Sessão de banco de dados de teste."""
    SessionTesting = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    session = SessionTesting()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def test_settings():
    """Configurações de teste."""
    return Settings(
        jwt_secret=JWTConfig.SECRET,
        db_driver="sqlite",
        db_dsn=":memory:",
        access_token_expire_minutes=JWTConfig.ACCESS_TOKEN_EXPIRE_MINUTES,
        refresh_token_expire_days=JWTConfig.REFRESH_TOKEN_EXPIRE_DAYS
    )


@pytest.fixture
def auth_use_case(test_session, test_settings):
    """AuthUseCase para testes."""
    usuario_repo = UsuarioRepository(test_session)
    perfil_repo = PerfilRepository(test_session)
    refresh_token_repo = RefreshTokenRepository(test_session)
    return AuthUseCase(usuario_repo, perfil_repo, refresh_token_repo, test_settings)


@pytest.fixture
def responsavel_use_case(test_session):
    """ResponsavelUseCase para testes."""
    responsavel_repo = ResponsavelRepository(test_session)
    crianca_repo = CriancaRepository(test_session)
    vinculo_repo = VinculoResponsavelCriancaRepository(test_session)
    return ResponsavelUseCase(responsavel_repo, crianca_repo, vinculo_repo, None)


# =============================================================================
# Testes de AuthUseCase
# =============================================================================

class TestAuthUseCase:
    """Testes para AuthUseCase."""
    
    def test_register_creates_user_and_profile(self, auth_use_case):
        """Testa se register cria usuário e perfil."""
        usuario = auth_use_case.register(
            email="test@email.com",
            senha="senha123",
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        
        assert usuario is not None
        assert usuario.email == "test@email.com"
        assert usuario.tipo_usuario == TipoUsuario.RESPONSAVEL
        assert usuario.ativo is True
        assert usuario.id is not None
    
    def test_register_hash_password(self, auth_use_case):
        """Testa se a senha é hasheada corretamente."""
        usuario = auth_use_case.register(
            email="hash@email.com",
            senha="senha123",
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        
        # Verifica se a senha foi hasheada (não é igual a original)
        assert usuario.senha_hash != "senha123"
        assert len(usuario.senha_hash) > len("senha123")
    
    def test_register_duplicate_email_raises_error(self, auth_use_case):
        """Testa se registro duplicado lança erro."""
        from app.services.auth_usecase import EmailEmUsoError
        
        # Primeiro registro
        auth_use_case.register(
            email="duplicate@email.com",
            senha="senha123",
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        
        # Segundo registro deve falhar
        with pytest.raises(EmailEmUsoError):
            auth_use_case.register(
                email="duplicate@email.com",
                senha="senha456",
                tipo_usuario=TipoUsuario.RESPONSAVEL
            )
    
    def test_login_success_returns_tokens(self, auth_use_case):
        """Testa se login retorna tokens."""
        # Registrar usuário
        auth_use_case.register(
            email="login@email.com",
            senha="senha123",
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        
        # Login
        result = auth_use_case.login("login@email.com", "senha123")
        
        assert len(result) == 5
        access_token, refresh_token, expires_in, usuario_id, tipo_usuario = result
        
        assert access_token is not None
        assert len(access_token) > 0
        assert refresh_token is not None
        assert len(refresh_token) > 0
        assert expires_in > 0
        assert usuario_id is not None
        assert tipo_usuario == TipoUsuario.RESPONSAVEL
    
    def test_login_invalid_credentials_raises_error(self, auth_use_case):
        """Testa se login com credenciais inválidas lança erro."""
        from app.services.auth_usecase import CredenciaisInvalidasError
        
        with pytest.raises(CredenciaisInvalidasError):
            auth_use_case.login("invalid@email.com", "wrongpassword")
    
    def test_login_wrong_password_raises_error(self, auth_use_case):
        """Testa se login com senha errada lança erro."""
        from app.services.auth_usecase import CredenciaisInvalidasError
        
        # Registrar usuário
        auth_use_case.register(
            email="wrong@email.com",
            senha="senha123",
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        
        # Login com senha errada
        with pytest.raises(CredenciaisInvalidasError):
            auth_use_case.login("wrong@email.com", "senhaerrada")


# =============================================================================
# Testes de ResponsavelUseCase
# =============================================================================

class TestResponsavelUseCase:
    """Testes para ResponsavelUseCase."""
    
    def test_cadastrar_responsavel_creates_responsavel(self, responsavel_use_case):
        """Testa se cadastrar responsável cria o responsável."""
        responsavel = responsavel_use_case.cadastrar_responsavel(
            nome="Responsável Teste",
            cpf="12345678900",
            telefone="11999999999",
            email="responsavel@email.com"
        )
        
        assert responsavel is not None
        assert responsavel.nome == "Responsável Teste"
        assert responsavel.cpf == "12345678900"
        assert responsavel.ativo is True
    
    def test_cadastrar_crianca_creates_crianca_and_vinculo(self, responsavel_use_case):
        """Testa se cadastrar criança cria criança e vínculo."""
        # Primeiro criar responsável
        responsavel = responsavel_use_case.cadastrar_responsavel(
            nome="Responsável Criança",
            cpf="12345678901",
            telefone="11999999998",
            email="responsavel.crianca@email.com"
        )
        
        # Cadastrar criança
        crianca = responsavel_use_case.cadastrar_crianca(
            responsavel_id=responsavel.id,
            nome="Criança Teste",
            data_nascimento=datetime(2015, 5, 15),
            escola="Escola Teste",
            serie="5o Ano"
        )
        
        assert crianca is not None
        assert crianca.nome == "Criança Teste"
        assert crianca.responsavel_principal_id == responsavel.id
        assert crianca.ativa is True
    
    def test_listar_criancas_returns_list(self, responsavel_use_case):
        """Testa se listar crianças retorna lista."""
        # Criar responsável
        responsavel = responsavel_use_case.cadastrar_responsavel(
            nome="Responsável Lista",
            cpf="12345678902",
            telefone="11999999997",
            email="responsavel.lista@email.com"
        )
        
        # Cadastrar crianças
        responsavel_use_case.cadastrar_crianca(
            responsavel_id=responsavel.id,
            nome="Criança 1",
            data_nascimento=datetime(2015, 5, 15),
            escola="Escola 1",
            serie="5o Ano"
        )
        
        responsavel_use_case.cadastrar_crianca(
            responsavel_id=responsavel.id,
            nome="Criança 2",
            data_nascimento=datetime(2016, 6, 16),
            escola="Escola 2",
            serie="6o Ano"
        )
        
        # Listar crianças
        criancas = responsavel_use_case.listar_criancas(responsavel.id)
        
        assert isinstance(criancas, list)
        assert len(criancas) == 2


# =============================================================================
# Testes de Repositories
# =============================================================================

class TestUsuarioRepository:
    """Testes para UsuarioRepository."""
    
    def test_create_usuario(self, test_session):
        """Testa criação de usuário."""
        repo = UsuarioRepository(test_session)
        
        usuario = Usuario(
            id="test-id",
            email="test@email.com",
            senha_hash="hashed_password",
            ativo=True,
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        
        created = repo.create(usuario)
        
        assert created.id == "test-id"
        assert created.email == "test@email.com"
    
    def test_get_by_email(self, test_session):
        """Testa busca de usuário por email."""
        repo = UsuarioRepository(test_session)
        
        # Criar usuário
        usuario = Usuario(
            id="test-id-2",
            email="find@email.com",
            senha_hash="hashed",
            ativo=True,
            tipo_usuario=TipoUsuario.MOTORISTA
        )
        repo.create(usuario)
        
        # Buscar por email
        found = repo.get_by_email("find@email.com")
        
        assert found is not None
        assert found.id == "test-id-2"
    
    def test_get_by_id(self, test_session):
        """Testa busca de usuário por ID."""
        repo = UsuarioRepository(test_session)
        
        # Criar usuário
        usuario = Usuario(
            id="test-id-3",
            email="find2@email.com",
            senha_hash="hashed",
            ativo=True,
            tipo_usuario=TipoUsuario.EMPRESA
        )
        repo.create(usuario)
        
        # Buscar por ID
        found = repo.get_by_id("test-id-3")
        
        assert found is not None
        assert found.email == "find2@email.com"


class TestPerfilRepository:
    """Testes para PerfilRepository."""
    
    def test_create_perfil(self, test_session):
        """Testa criação de perfil."""
        # Criar usuário primeiro
        usuario_repo = UsuarioRepository(test_session)
        usuario = Usuario(
            id="usuario-perfil-id",
            email="usuario@email.com",
            senha_hash="hashed",
            ativo=True,
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        usuario_repo.create(usuario)
        
        # Criar perfil
        perfil_repo = PerfilRepository(test_session)
        perfil = Perfil(
            id="perfil-id",
            usuario_id=usuario.id,
            responsavel_id="responsavel-id"
        )
        created = perfil_repo.create(perfil)
        
        assert created.id == "perfil-id"
        assert created.usuario_id == usuario.id
    
    def test_get_by_usuario_id(self, test_session):
        """Testa busca de perfil por usuário ID."""
        # Criar usuário
        usuario_repo = UsuarioRepository(test_session)
        usuario = Usuario(
            id="usuario-perfil-id-2",
            email="usuario2@email.com",
            senha_hash="hashed",
            ativo=True,
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        usuario_repo.create(usuario)
        
        # Criar perfil
        perfil_repo = PerfilRepository(test_session)
        perfil = Perfil(
            id="perfil-id-2",
            usuario_id=usuario.id,
            responsavel_id="responsavel-id-2"
        )
        perfil_repo.create(perfil)
        
        # Buscar perfil
        found = perfil_repo.get_by_usuario_id(usuario.id)
        
        assert found is not None
        assert found.id == "perfil-id-2"


# =============================================================================
# Execução dos Testes
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
