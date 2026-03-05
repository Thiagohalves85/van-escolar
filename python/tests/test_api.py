"""
Testes unitários para API Van Escolar

Executar testes:
    pytest tests/ -v --cov=app

Executar testes com relatório HTML:
    pytest tests/ -v --cov=app --cov-report=html
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import sys
from pathlib import Path

# Adicionar app ao path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.main import app
from app.database.connection import Base, get_db
from app.config.settings import Settings
from tests.constants import (
    HTTPStatus,
    TestCredentials,
    CriancaData,
    VanData,
    MotoristaData,
    EmpresaData,
    Messages,
)


# =============================================================================
# Fixtures
# =============================================================================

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
def client(test_session, test_settings):
    """Cliente de teste para a API."""
    def override_get_db():
        try:
            yield test_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


@pytest.fixture
def auth_client(client):
    """Cliente autenticado para testes."""
    # Registrar usuário de teste
    client.post("/api/auth/register", json={
        "email": TestCredentials.EMAIL,
        "senha": TestCredentials.PASSWORD,
        "tipo_usuario": "RESPONSAVEL"
    })
    
    # Fazer login
    login_response = client.post("/api/auth/login", json={
        "email": TestCredentials.EMAIL,
        "senha": TestCredentials.PASSWORD
    })
    
    token = login_response.json()["token"]
    client.headers["Authorization"] = f"Bearer {token}"
    
    return client


# =============================================================================
# Testes de Health Check
# =============================================================================

class TestHealthCheck:
    """Testes para endpoint de health check."""
    
    def test_health_check_returns_healthy_status(self, client):
        """Testa se o health check retorna status saudável."""
        response = client.get("/health")
        assert response.status_code == HTTPStatus.OK
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data


# =============================================================================
# Testes de Autenticação
# =============================================================================

class TestAuth:
    """Testes para endpoints de autenticação."""
    
    def test_register_responsavel_returns_created(self, client):
        """Testa registro de responsável."""
        response = client.post("/api/auth/register", json={
            "email": TestCredentials.EMAIL_RESPONSAVEL,
            "senha": TestCredentials.PASSWORD,
            "tipo_usuario": "RESPONSAVEL"
        })
        assert response.status_code == HTTPStatus.CREATED
        data = response.json()
        assert "user_id" in data
        assert data["message"] == Messages.USER_REGISTERED
    
    def test_register_motorista_returns_created(self, client):
        """Testa registro de motorista."""
        response = client.post("/api/auth/register/motorista", json={
            "email": TestCredentials.EMAIL_MOTORISTA,
            "nome": MotoristaData.NOME,
            "telefone": MotoristaData.TELEFONE,
            "cpf": MotoristaData.CPF,
            "cnh": MotoristaData.CNH
        })
        assert response.status_code == HTTPStatus.CREATED
    
    def test_register_empresa_returns_created(self, client):
        """Testa registro de empresa."""
        response = client.post("/api/auth/register/empresa", json={
            "email": TestCredentials.EMAIL_EMPRESA,
            "nome": EmpresaData.NOME,
            "telefone": EmpresaData.TELEFONE,
            "cnpj": EmpresaData.CNPJ
        })
        assert response.status_code == HTTPStatus.CREATED
    
    def test_register_duplicate_email_returns_conflict(self, client):
        """Testa registro com email duplicado."""
        # Primeiro registro
        client.post("/api/auth/register", json={
            "email": "duplicate@email.com",
            "senha": TestCredentials.PASSWORD,
            "tipo_usuario": "RESPONSAVEL"
        })
        
        # Segundo registro com mesmo email
        response = client.post("/api/auth/register", json={
            "email": "duplicate@email.com",
            "senha": "senha456",
            "tipo_usuario": "RESPONSAVEL"
        })
        assert response.status_code == HTTPStatus.CONFLICT
    
    def test_login_success_returns_tokens(self, client):
        """Testa login bem-sucedido."""
        # Registrar usuário
        client.post("/api/auth/register", json={
            "email": "login@email.com",
            "senha": TestCredentials.PASSWORD,
            "tipo_usuario": "RESPONSAVEL"
        })
        
        # Login
        response = client.post("/api/auth/login", json={
            "email": "login@email.com",
            "senha": TestCredentials.PASSWORD
        })
        assert response.status_code == HTTPStatus.OK
        data = response.json()
        assert "token" in data
        assert "refresh_token" in data
        assert "usuario_id" in data
        assert "tipo_usuario" in data
    
    def test_login_invalid_credentials_returns_unauthorized(self, client):
        """Testa login com credenciais inválidas."""
        response = client.post("/api/auth/login", json={
            "email": "invalid@email.com",
            "senha": "wrongpassword"
        })
        assert response.status_code == HTTPStatus.UNAUTHORIZED
    
    def test_get_me_returns_user_profile(self, auth_client):
        """Testa obtenção de perfil do usuário."""
        response = auth_client.get("/api/auth/me")
        assert response.status_code == HTTPStatus.OK
        data = response.json()
        assert "id" in data
        assert "email" in data
        assert "tipo_usuario" in data


# =============================================================================
# Testes de Responsável
# =============================================================================

class TestResponsavel:
    """Testes para endpoints de responsável."""
    
    def test_cadastrar_crianca_returns_created(self, auth_client):
        """Testa cadastro de criança."""
        # Primeiro obter usuário_id do token
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Cadastrar criança
        response = auth_client.post(f"/api/responsaveis/{usuario_id}/criancas", json={
            "nome": CriancaData.NOME,
            "data_nascimento": CriancaData.DATA_NASCIMENTO,
            "escola": CriancaData.ESCOLA,
            "serie": CriancaData.SERIE
        })
        assert response.status_code == HTTPStatus.CREATED
        data = response.json()
        assert "id" in data
        assert data["nome"] == CriancaData.NOME
        assert data["responsavel_principal_id"] == usuario_id
    
    def test_listar_criancas_returns_list(self, auth_client):
        """Testa listagem de crianças."""
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Cadastrar criança
        auth_client.post(f"/api/responsaveis/{usuario_id}/criancas", json={
            "nome": "Criança Listagem",
            "data_nascimento": "2016-06-16",
            "escola": "Escola Listagem",
            "serie": "6o Ano"
        })
        
        # Listar crianças
        response = auth_client.get(f"/api/responsaveis/{usuario_id}/criancas")
        assert response.status_code == HTTPStatus.OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
    
    def test_cancelar_dia_returns_success(self, auth_client):
        """Testa cancelamento de dia de transporte."""
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Cadastrar criança
        crianca_response = auth_client.post(f"/api/responsaveis/{usuario_id}/criancas", json={
            "nome": "Criança Cancelamento",
            "data_nascimento": "2017-07-17",
            "escola": "Escola Cancelamento",
            "serie": "7o Ano"
        })
        crianca_id = crianca_response.json()["id"]
        
        # Cancelar dia
        response = auth_client.post(
            f"/api/responsaveis/{usuario_id}/criancas/{crianca_id}/cancelar-dia",
            json={
                "data": "2026-03-02",
                "motorista_id": "motorista-teste"
            }
        )
        assert response.status_code == HTTPStatus.OK


# =============================================================================
# Testes de Motorista
# =============================================================================

class TestMotorista:
    """Testes para endpoints de motorista."""
    
    def test_notificar_busca_returns_success(self, auth_client):
        """Testa notificação de busca."""
        # Registrar como motorista
        auth_client.post("/api/auth/register/motorista", json={
            "email": "mot.test@email.com",
            "nome": "Motorista Notificação",
            "telefone": MotoristaData.TELEFONE,
            "cpf": MotoristaData.CPF,
            "cnh": MotoristaData.CNH
        })
        
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Notificar busca
        response = auth_client.post(f"/api/motoristas/{usuario_id}/notificacoes/busca", json={
            "crianca_id": "crianca-teste-id",
            "responsavel_id": "responsavel-teste-id"
        })
        assert response.status_code == HTTPStatus.OK
    
    def test_notificar_entrega_returns_success(self, auth_client):
        """Testa notificação de entrega."""
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Notificar entrega
        response = auth_client.post(f"/api/motoristas/{usuario_id}/notificacoes/entrega", json={
            "crianca_id": "crianca-teste-id",
            "responsavel_id": "responsavel-teste-id"
        })
        assert response.status_code == HTTPStatus.OK
    
    def test_notificar_imprevisto_returns_success(self, auth_client):
        """Testa notificação de imprevisto."""
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Notificar imprevisto
        response = auth_client.post(f"/api/motoristas/{usuario_id}/notificacoes/imprevisto", json={
            "responsavel_id": "responsavel-teste-id",
            "mensagem": "Teste de imprevisto"
        })
        assert response.status_code == HTTPStatus.OK


# =============================================================================
# Testes de Empresa
# =============================================================================

class TestEmpresa:
    """Testes para endpoints de empresa."""
    
    def test_cadastrar_van_returns_created(self, auth_client):
        """Testa cadastro de van."""
        # Registrar como empresa
        auth_client.post("/api/auth/register/empresa", json={
            "email": "emp.test@email.com",
            "nome": EmpresaData.NOME,
            "telefone": EmpresaData.TELEFONE,
            "cnpj": EmpresaData.CNPJ
        })
        
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Cadastrar van
        response = auth_client.post(f"/api/empresas/{usuario_id}/vans", json={
            "placa": VanData.PLACA,
            "modelo": VanData.MODELO,
            "cor": VanData.COR,
            "capacidade": VanData.CAPACIDADE
        })
        assert response.status_code == HTTPStatus.CREATED
        data = response.json()
        assert "id" in data
        assert data["placa"] == VanData.PLACA


# =============================================================================
# Testes de Notificações
# =============================================================================

class TestNotificacoes:
    """Testes para endpoints de notificações."""
    
    def test_listar_notificacoes_returns_list(self, auth_client):
        """Testa listagem de notificações."""
        # Obter usuário_id
        me_response = auth_client.get("/api/auth/me")
        usuario_id = me_response.json()["id"]
        
        # Listar notificações
        response = auth_client.get(f"/api/usuarios/{usuario_id}/notificacoes")
        assert response.status_code == HTTPStatus.OK
        assert isinstance(response.json(), list)


# =============================================================================
# Execução dos Testes
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
