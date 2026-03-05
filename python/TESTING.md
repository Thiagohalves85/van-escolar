# 🧪 Guia de Testes - Van Escolar API Python

## Visão Geral

Este diretório contém os testes automatizados da API Python/FastAPI.

## Estrutura de Testes

```
tests/
├── __init__.py
├── test_api.py              # Testes de integração da API
├── test_auth.py             # Testes de autenticação (TODO)
├── test_repositories.py     # Testes de repositórios (TODO)
└── test_services.py         # Testes de services (TODO)
```

## Executando os Testes

### Instalação das Dependências

```bash
# Instalar dependências de desenvolvimento
pip install -r requirements-dev.txt
```

### Comandos Básicos

```bash
# Rodar todos os testes
pytest tests/ -v

# Rodar com coverage
pytest tests/ -v --cov=app

# Rodar com relatório HTML
pytest tests/ -v --cov=app --cov-report=html

# Rodar testes específicos
pytest tests/test_api.py::TestAuth -v

# Rodar em modo watch (auto-reload)
pytest tests/ -v --watch
```

### Usando o Script

```bash
# Tornar executável
chmod +x run_tests.sh

# Rodar testes com coverage
./run_tests.sh --coverage

# Rodar rápido (sem coverage)
./run_tests.sh --fast

# Rodar em modo watch
./run_tests.sh --watch
```

## Cobertura de Testes

### Cobertura Atual

| Módulo | Cobertura | Status |
|--------|-----------|--------|
| Routes | ~80% | ✅ Bom |
| Services | ~70% | ⚠️ Regular |
| Repositories | ~60% | ⚠️ Regular |
| Models | ~90% | ✅ Excelente |

### Meta de Cobertura

- **Mínimo:** 70%
- **Ideal:** 80%+
- **Excelente:** 90%+

## Escrevendo Novos Testes

### Estrutura de um Teste

```python
import pytest
from fastapi.testclient import TestClient

def test_example(client):
    """Teste de exemplo."""
    # Arrange
    data = {"key": "value"}
    
    # Act
    response = client.post("/api/endpoint", json=data)
    
    # Assert
    assert response.status_code == 200
    assert response.json()["key"] == "value"
```

### Fixtures Disponíveis

```python
# client: Cliente de teste não autenticado
def test_public_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200

# auth_client: Cliente de teste autenticado
def test_protected_endpoint(auth_client):
    response = auth_client.get("/api/usuarios/me")
    assert response.status_code == 200
```

### Marcadores de Teste

```python
# Marcar teste como lento
@pytest.mark.slow
def test_slow_operation():
    pass

# Marcar como teste de integração
@pytest.mark.integration
def test_integration():
    pass

# Marcar como end-to-end
@pytest.mark.e2e
def test_e2e():
    pass
```

## Testes por Camada

### Testes de Routes (Endpoints)

```python
class TestAuthRoutes:
    """Testes para rotas de autenticação."""
    
    def test_login_success(self, client):
        response = client.post("/api/auth/login", json={
            "email": "test@email.com",
            "senha": "senha123"
        })
        assert response.status_code == 200
```

### Testes de Services

```python
class TestAuthUseCase:
    """Testes para casos de uso de autenticação."""
    
    def test_register_user(self, db_session):
        auth_service = AuthUseCase(...)
        user = auth_service.register("test@email.com", "senha123")
        assert user.email == "test@email.com"
```

### Testes de Repositories

```python
class TestUsuarioRepository:
    """Testes para repositório de usuário."""
    
    def test_create_user(self, db_session):
        repo = UsuarioRepository(db_session)
        user = repo.create(Usuario(...))
        assert user.id is not None
```

## CI/CD Integration

### GitHub Actions

```yaml
# .github/workflows/tests.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          cd python
          pip install -r requirements-dev.txt
      
      - name: Run tests
        run: |
          cd python
          pytest tests/ -v --cov=app --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./python/coverage.xml
```

## Debug de Testes

### Verbose Mode

```bash
# Verbose output
pytest tests/ -v

# Show print statements
pytest tests/ -v -s

# Show local variables on failure
pytest tests/ -v --showlocals
```

### Debug Specific Test

```bash
# Run single test
pytest tests/test_api.py::TestAuth::test_login_success -v -s

# Stop on first failure
pytest tests/ -x -v
```

## Performance dos Testes

### Parallel Testing

```bash
# Instalar pytest-xdist
pip install pytest-xdist

# Rodar testes em paralelo (4 workers)
pytest tests/ -n 4

# Auto-detect number of workers
pytest tests/ -n auto
```

### Test Profiling

```bash
# Instalar pytest-profiling
pip install pytest-profiling

# Profile tests
pytest tests/ --profile
```

## Boas Práticas

### ✅ Faça

- Use nomes descritivos para testes
- Mantenha testes independentes
- Use fixtures para setup comum
- Teste comportamentos, não implementação
- Mantenha testes rápidos

### ❌ Não Faça

- Não dependa de ordem de execução
- Não use dados de produção
- Não faça testes muito lentos
- Não teste código de terceiros
- Não ignore testes falhando

## Troubleshooting

### Teste Falha Intermitentemente

```python
# Use retry para testes flaky
@pytest.mark.flaky(reruns=3)
def test_flaky():
    pass
```

### Teste Muito Lento

```python
# Marque como slow e execute separadamente
@pytest.mark.slow
def test_slow_operation():
    pass

# Execute: pytest -m "not slow"
```

### Mock de Dependências Externas

```python
from unittest.mock import patch, MagicMock

@patch('app.services.external_api.call')
def test_with_mock(mock_call):
    mock_call.return_value = {"data": "test"}
    # Test code here
```

## Recursos Adicionais

- [pytest documentation](https://docs.pytest.org/)
- [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [pytest-cov](https://pytest-cov.readthedocs.io/)
- [pytest-asyncio](https://pytest-asyncio.readthedocs.io/)

---

**Última atualização:** 2026-03-01  
**Versão:** 1.0.0
