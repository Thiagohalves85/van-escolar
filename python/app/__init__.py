"""
Van Escolar API - Aplicação Python/FastAPI

API de gerenciamento de transporte escolar desenvolvida em Python com FastAPI e SQLAlchemy.

Módulos:
    - config: Configurações da aplicação
    - database: Conexão e migrations do banco de dados
    - models: Models SQLAlchemy (entidades do domínio)
    - repositories: Repositórios (acesso a dados)
    - routes: Rotas FastAPI (handlers/ controllers)
    - schemas: Schemas Pydantic (validação e serialização)
    - services: Services (regras de negócio / use cases)

Exemplo de uso:
    ```python
    from app.main import app
    
    # A aplicação FastAPI está pronta para uso
    # Execute com: uvicorn app.main:app --reload
    ```

Links:
    - Documentação: /docs
    - ReDoc: /redoc
    - Health Check: /health
"""

__version__ = "1.0.0"
__author__ = "Van Escolar Team"
__email__ = "contato@vanescolar.com"
