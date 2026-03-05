"""Migrations do banco de dados."""
from sqlalchemy import text
from sqlalchemy.orm import Session


def run_migrations(db: Session, is_sqlite: bool = True) -> None:
    """
    Cria tabelas do banco de dados.
    
    Args:
        db: Sessão do banco de dados
        is_sqlite: Se True, usa sintaxe SQLite; caso contrário, usa PostgreSQL
    """
    queries = [
        """CREATE TABLE IF NOT EXISTS usuarios (
            id VARCHAR(36) PRIMARY KEY,
            email VARCHAR(255) UNIQUE NOT NULL,
            cpf_cnpj VARCHAR(20) UNIQUE,
            senha_hash VARCHAR(255) NOT NULL,
            ativo BOOLEAN DEFAULT true,
            tipo_usuario VARCHAR(50) NOT NULL,
            primeiro_acesso BOOLEAN DEFAULT false,
            created_at TIMESTAMP,
            updated_at TIMESTAMP
        )""",
        
        """CREATE TABLE IF NOT EXISTS perfis (
            id VARCHAR(36) PRIMARY KEY,
            usuario_id VARCHAR(36) NOT NULL,
            empresa_id VARCHAR(36),
            motorista_id VARCHAR(36),
            responsavel_id VARCHAR(36),
            created_at TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS empresas (
            id VARCHAR(36) PRIMARY KEY,
            nome VARCHAR(255) NOT NULL,
            cnpj VARCHAR(50) UNIQUE,
            email VARCHAR(255),
            telefone VARCHAR(50),
            endereco_completo TEXT,
            ativa BOOLEAN DEFAULT true,
            created_at TIMESTAMP,
            updated_at TIMESTAMP
        )""",
        
        """CREATE TABLE IF NOT EXISTS motoristas (
            id VARCHAR(36) PRIMARY KEY,
            nome VARCHAR(255) NOT NULL,
            cpf VARCHAR(50) UNIQUE,
            cnh VARCHAR(50),
            telefone VARCHAR(50),
            ativo BOOLEAN DEFAULT true,
            empresa_id VARCHAR(36),
            created_at TIMESTAMP,
            updated_at TIMESTAMP,
            FOREIGN KEY (empresa_id) REFERENCES empresas(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS responsaveis (
            id VARCHAR(36) PRIMARY KEY,
            nome VARCHAR(255) NOT NULL,
            cpf VARCHAR(50) UNIQUE,
            telefone VARCHAR(50),
            email VARCHAR(255),
            ativo BOOLEAN DEFAULT true,
            created_at TIMESTAMP,
            updated_at TIMESTAMP
        )""",
        
        """CREATE TABLE IF NOT EXISTS criancas (
            id VARCHAR(36) PRIMARY KEY,
            nome VARCHAR(255) NOT NULL,
            data_nascimento TIMESTAMP,
            escola VARCHAR(255),
            serie VARCHAR(50),
            responsavel_principal_id VARCHAR(36),
            ativa BOOLEAN DEFAULT true,
            created_at TIMESTAMP,
            updated_at TIMESTAMP,
            FOREIGN KEY (responsavel_principal_id) REFERENCES responsaveis(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS vans (
            id VARCHAR(36) PRIMARY KEY,
            placa VARCHAR(20) NOT NULL,
            modelo VARCHAR(100),
            cor VARCHAR(50),
            capacidade INTEGER DEFAULT 0,
            empresa_id VARCHAR(36),
            motorista_id VARCHAR(36),
            ativa BOOLEAN DEFAULT true,
            created_at TIMESTAMP,
            updated_at TIMESTAMP,
            FOREIGN KEY (empresa_id) REFERENCES empresas(id),
            FOREIGN KEY (motorista_id) REFERENCES motoristas(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS responsavel_crianca (
            id VARCHAR(36) PRIMARY KEY,
            responsavel_id VARCHAR(36) NOT NULL,
            crianca_id VARCHAR(36) NOT NULL,
            tipo_vinculo VARCHAR(50),
            created_at TIMESTAMP,
            FOREIGN KEY (responsavel_id) REFERENCES responsaveis(id),
            FOREIGN KEY (crianca_id) REFERENCES criancas(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS van_crianca (
            id VARCHAR(36) PRIMARY KEY,
            van_id VARCHAR(36) NOT NULL,
            crianca_id VARCHAR(36) NOT NULL,
            ativa BOOLEAN DEFAULT true,
            created_at TIMESTAMP,
            FOREIGN KEY (van_id) REFERENCES vans(id),
            FOREIGN KEY (crianca_id) REFERENCES criancas(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS notificacoes (
            id VARCHAR(36) PRIMARY KEY,
            tipo VARCHAR(50) NOT NULL,
            mensagem TEXT NOT NULL,
            crianca_id VARCHAR(36),
            responsavel_id VARCHAR(36),
            motorista_id VARCHAR(36),
            empresa_id VARCHAR(36),
            van_id VARCHAR(36),
            lida BOOLEAN DEFAULT false,
            canal VARCHAR(50),
            created_at TIMESTAMP,
            updated_at TIMESTAMP,
            FOREIGN KEY (crianca_id) REFERENCES criancas(id),
            FOREIGN KEY (responsavel_id) REFERENCES responsaveis(id),
            FOREIGN KEY (motorista_id) REFERENCES motoristas(id),
            FOREIGN KEY (empresa_id) REFERENCES empresas(id),
            FOREIGN KEY (van_id) REFERENCES vans(id)
        )""",
        
        """CREATE TABLE IF NOT EXISTS refresh_tokens (
            id VARCHAR(36) PRIMARY KEY,
            usuario_id VARCHAR(36) NOT NULL,
            token VARCHAR(255) UNIQUE NOT NULL,
            expires_at TIMESTAMP NOT NULL,
            revoked BOOLEAN DEFAULT false,
            created_at TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )""",
    ]
    
    # Índices para performance
    indices = [
        "CREATE INDEX IF NOT EXISTS idx_vans_empresa_id ON vans(empresa_id)",
        "CREATE INDEX IF NOT EXISTS idx_motoristas_empresa_id ON motoristas(empresa_id)",
        "CREATE INDEX IF NOT EXISTS idx_notificacoes_responsavel_id ON notificacoes(responsavel_id)",
        "CREATE INDEX IF NOT EXISTS idx_refresh_tokens_usuario_id ON refresh_tokens(usuario_id)",
        "CREATE INDEX IF NOT EXISTS idx_criancas_responsavel_principal_id ON criancas(responsavel_principal_id)",
        "CREATE INDEX IF NOT EXISTS idx_usuarios_email ON usuarios(email)",
        "CREATE INDEX IF NOT EXISTS idx_vans_placa ON vans(placa)",
    ]

    # Índices para novas colunas (só funcionam se a coluna existir)
    indices_novas_colunas = [
        "CREATE INDEX IF NOT EXISTS idx_usuarios_cpf_cnpj ON usuarios(cpf_cnpj)",
    ]
    
    for query in queries + indices:
        db.execute(text(query))

    # Migrações para bancos existentes (adicionar novas colunas e índices)
    migrações_existentes = [
        # Adicionar coluna cpf_cnpj se não existir
        """ALTER TABLE usuarios ADD COLUMN cpf_cnpj VARCHAR(20)""",
        # Adicionar coluna primeiro_acesso se não existir
        """ALTER TABLE usuarios ADD COLUMN primeiro_acesso BOOLEAN DEFAULT false""",
        # Adicionar coluna fcm_token se não existir
        """ALTER TABLE usuarios ADD COLUMN fcm_token VARCHAR(255)""",
    ]

    # Executar migrações (ignorar erros se colunas já existirem)
    for migracao in migrações_existentes:
        try:
            db.execute(text(migracao))
        except Exception:
            pass  # Coluna já existe

    # Criar índices das novas colunas (ignorar erros se já existirem)
    for indice in indices_novas_colunas:
        try:
            db.execute(text(indice))
        except Exception:
            pass  # Índice já existe ou coluna não existe

    db.commit()
