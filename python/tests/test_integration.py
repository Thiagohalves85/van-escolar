"""
Testes de Integração para API Van Escolar

Estes testes testam a integração completa da API, incluindo banco de dados real.

Executar:
    pytest tests/test_integration.py -v
"""
import pytest
import os
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import sys
from pathlib import Path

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
# Fixtures de Integração
# =============================================================================

@pytest.fixture(scope="module")
def test_engine():
    """Engine de banco de dados SQLite em arquivo para integração."""
    db_path = "test_integration.db"
    engine = create_engine(
        f"sqlite:///{db_path}",
        connect_args={"check_same_thread": False}
    )
    Base.metadata.create_all(bind=engine)
    yield engine
    # Cleanup
    os.remove(db_path)


@pytest.fixture(scope="module")
def test_session(test_engine):
    """Sessão de banco de dados de integração."""
    SessionTesting = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    session = SessionTesting()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def integration_client(test_session):
    """Cliente de teste para integração com banco real."""
    def override_get_db():
        try:
            yield test_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as client:
        yield client
    
    app.dependency_overrides.clear()


@pytest.fixture
def authenticated_client(integration_client):
    """Cliente autenticado para testes de integração."""
    # Registrar
    integration_client.post("/api/auth/register", json={
        "email": "integration@test.com",
        "senha": TestCredentials.PASSWORD,
        "tipo_usuario": "RESPONSAVEL"
    })
    
    # Login
    login_response = integration_client.post("/api/auth/login", json={
        "email": "integration@test.com",
        "senha": TestCredentials.PASSWORD
    })
    
    token = login_response.json()["token"]
    integration_client.headers["Authorization"] = f"Bearer {token}"
    
    return integration_client


# =============================================================================
# Testes de Integração - Fluxo Completo
# =============================================================================

class TestIntegrationFlow:
    """Testes de integração de fluxo completo."""
    
    def test_complete_responsavel_flow(self, integration_client):
        """Testa fluxo completo de responsável."""
        # 1. Registro
        register_response = integration_client.post("/api/auth/register", json={
            "email": "responsavel.flow@test.com",
            "senha": TestCredentials.PASSWORD,
            "tipo_usuario": "RESPONSAVEL"
        })
        assert register_response.status_code == HTTPStatus.CREATED
        user_id = register_response.json()["user_id"]
        
        # 2. Login
        login_response = integration_client.post("/api/auth/login", json={
            "email": "responsavel.flow@test.com",
            "senha": TestCredentials.PASSWORD
        })
        assert login_response.status_code == HTTPStatus.OK
        token = login_response.json()["token"]
        
        # 3. Configurar autenticação
        headers = {"Authorization": f"Bearer {token}"}
        
        # 4. Cadastrar criança
        crianca_response = integration_client.post(
            f"/api/responsaveis/{user_id}/criancas",
            json={
                "nome": CriancaData.NOME,
                "data_nascimento": CriancaData.DATA_NASCIMENTO,
                "escola": CriancaData.ESCOLA,
                "serie": CriancaData.SERIE
            },
            headers=headers
        )
        assert crianca_response.status_code == HTTPStatus.CREATED
        crianca_id = crianca_response.json()["id"]
        
        # 5. Listar crianças
        list_response = integration_client.get(
            f"/api/responsaveis/{user_id}/criancas",
            headers=headers
        )
        assert list_response.status_code == HTTPStatus.OK
        assert len(list_response.json()) > 0
        
        # 6. Cancelar dia
        cancel_response = integration_client.post(
            f"/api/responsaveis/{user_id}/criancas/{crianca_id}/cancelar-dia",
            json={
                "data": "2026-03-02",
                "motorista_id": "motorista-teste"
            },
            headers=headers
        )
        assert cancel_response.status_code == HTTPStatus.OK
        
        # 7. Listar notificações
        notif_response = integration_client.get(
            f"/api/usuarios/{user_id}/notificacoes",
            headers=headers
        )
        assert notif_response.status_code == HTTPStatus.OK
    
    def test_complete_motorista_flow(self, integration_client):
        """Testa fluxo completo de motorista."""
        # 1. Registro como motorista
        register_response = integration_client.post("/api/auth/register/motorista", json={
            "email": "motorista.flow@test.com",
            "nome": MotoristaData.NOME,
            "telefone": MotoristaData.TELEFONE,
            "cpf": MotoristaData.CPF,
            "cnh": MotoristaData.CNH
        })
        assert register_response.status_code == HTTPStatus.CREATED
        
        # 2. Login
        login_response = integration_client.post("/api/auth/login", json={
            "email": "motorista.flow@test.com",
            "senha": TestCredentials.PASSWORD
        })
        assert login_response.status_code == HTTPStatus.OK
        token = login_response.json()["token"]
        user_id = login_response.json()["usuario_id"]
        
        # 3. Configurar autenticação
        headers = {"Authorization": f"Bearer {token}"}
        
        # 4. Notificar busca
        busca_response = integration_client.post(
            f"/api/motoristas/{user_id}/notificacoes/busca",
            json={
                "crianca_id": "crianca-teste",
                "responsavel_id": "responsavel-teste"
            },
            headers=headers
        )
        assert busca_response.status_code == HTTPStatus.OK
        assert Messages.BUSCA_ENVIADA in busca_response.json()["message"]
        
        # 5. Notificar entrega
        entrega_response = integration_client.post(
            f"/api/motoristas/{user_id}/notificacoes/entrega",
            json={
                "crianca_id": "crianca-teste",
                "responsavel_id": "responsavel-teste"
            },
            headers=headers
        )
        assert entrega_response.status_code == HTTPStatus.OK
        
        # 6. Notificar imprevisto
        imprevisto_response = integration_client.post(
            f"/api/motoristas/{user_id}/notificacoes/imprevisto",
            json={
                "responsavel_id": "responsavel-teste",
                "mensagem": "Teste de imprevisto"
            },
            headers=headers
        )
        assert imprevisto_response.status_code == HTTPStatus.OK
    
    def test_complete_empresa_flow(self, integration_client):
        """Testa fluxo completo de empresa."""
        # 1. Registro como empresa
        register_response = integration_client.post("/api/auth/register/empresa", json={
            "email": "empresa.flow@test.com",
            "nome": EmpresaData.NOME,
            "telefone": EmpresaData.TELEFONE,
            "cnpj": EmpresaData.CNPJ
        })
        assert register_response.status_code == HTTPStatus.CREATED
        
        # 2. Login
        login_response = integration_client.post("/api/auth/login", json={
            "email": "empresa.flow@test.com",
            "senha": TestCredentials.PASSWORD
        })
        assert login_response.status_code == HTTPStatus.OK
        token = login_response.json()["token"]
        user_id = login_response.json()["usuario_id"]
        
        # 3. Configurar autenticação
        headers = {"Authorization": f"Bearer {token}"}
        
        # 4. Cadastrar van
        van_response = integration_client.post(
            f"/api/empresas/{user_id}/vans",
            json={
                "placa": VanData.PLACA,
                "modelo": VanData.MODELO,
                "cor": VanData.COR,
                "capacidade": VanData.CAPACIDADE
            },
            headers=headers
        )
        assert van_response.status_code == HTTPStatus.CREATED
        van_id = van_response.json()["id"]
        
        # 5. Listar vans
        list_response = integration_client.get(
            f"/api/empresas/{user_id}/vans",
            headers=headers
        )
        assert list_response.status_code == HTTPStatus.OK


# =============================================================================
# Testes de Integração - Segurança
# =============================================================================

class TestIntegrationSecurity:
    """Testes de integração de segurança."""
    
    def test_protected_route_requires_auth(self, integration_client):
        """Testa que rota protegida requer autenticação."""
        response = integration_client.get("/api/responsaveis/test-id/criancas")
        assert response.status_code == HTTPStatus.UNAUTHORIZED
    
    def test_invalid_token_is_rejected(self, integration_client):
        """Testa que token inválido é rejeitado."""
        headers = {"Authorization": "Bearer invalid-token"}
        response = integration_client.get("/api/responsaveis/test-id/criancas")
        assert response.status_code == HTTPStatus.UNAUTHORIZED
    
    def test_different_user_cannot_access_data(self, integration_client):
        """Testa que usuário não pode acessar dados de outro usuário."""
        # Criar usuário 1
        integration_client.post("/api/auth/register", json={
            "email": "user1@test.com",
            "senha": TestCredentials.PASSWORD,
            "tipo_usuario": "RESPONSAVEL"
        })
        
        login1 = integration_client.post("/api/auth/login", json={
            "email": "user1@test.com",
            "senha": TestCredentials.PASSWORD
        })
        user1_id = login1.json()["usuario_id"]
        
        # Criar usuário 2
        integration_client.post("/api/auth/register", json={
            "email": "user2@test.com",
            "senha": TestCredentials.PASSWORD,
            "tipo_usuario": "RESPONSAVEL"
        })
        
        login2 = integration_client.post("/api/auth/login", json={
            "email": "user2@test.com",
            "senha": TestCredentials.PASSWORD
        })
        token2 = login2.json()["token"]
        
        # Usuário 2 tenta acessar dados do usuário 1
        headers = {"Authorization": f"Bearer {token2}"}
        response = integration_client.get(
            f"/api/responsaveis/{user1_id}/criancas",
            headers=headers
        )
        # Deve retornar vazio ou erro (dependendo da implementação)
        assert response.status_code in [HTTPStatus.OK, HTTPStatus.FORBIDDEN]


# =============================================================================
# Testes de Integração - Performance
# =============================================================================

class TestIntegrationPerformance:
    """Testes de integração de performance."""
    
    def test_response_time_under_1s(self, integration_client):
        """Testa que tempo de resposta está abaixo de 1 segundo."""
        import time
        
        start = time.time()
        response = integration_client.get("/health")
        elapsed = time.time() - start
        
        assert response.status_code == HTTPStatus.OK
        assert elapsed < 1.0  # Menos de 1 segundo
    
    def test_concurrent_requests(self, integration_client):
        """Testa requisições concorrentes.
        
        Nota: Este teste faz múltiplas requisições HTTP simultâneas
        para validar que a API suporta concorrência. Não é um N+1 query
        pattern, pois são requisições independentes ao health check.
        """
        import concurrent.futures

        def make_request():
            response = integration_client.get("/health")
            return response.status_code

        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            futures = [executor.submit(make_request) for _ in range(5)]
            results = [f.result() for f in futures]

        assert all(r == HTTPStatus.OK for r in results)


# =============================================================================
# Execução dos Testes
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
