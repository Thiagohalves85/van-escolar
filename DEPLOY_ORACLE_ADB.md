# 🚀 Deploy com Oracle Autonomous Database Always Free

## 📋 Visão Geral

Este guia cobre o deploy da aplicação Van Escolar usando:
1. **Oracle Autonomous Database (ADB)** - Banco de dados PostgreSQL gratuito
2. **Oracle Compute Instance** - Servidor para rodar a API
3. **Firebase Cloud Messaging** - Notificações push
4. **Flutter APK** - Aplicativo mobile configurado para produção

---

## 🎁 Oracle Cloud Free Tier - Recursos Incluídos

### Autonomous Database Always Free
- **Armazenamento:** 20 GB
- **OCPUs:** 1 OCPU
- **Memória:** 20 GB
- **Conexões:** Até 20 conexões simultâneas
- **Backup:** Automático e manual

### Compute Instance Always Free
- **Shape:** VM.Standard.A1.Flex
- **OCPUs:** Até 4 OCPUs
- **Memória:** Até 24 GB RAM
- **Storage:** 200 GB total (block volume)

**Custo: $0/mês** ✅

---

## 🔧 Pré-requisitos

### 1. Conta Oracle Cloud

- [ ] Conta Oracle Cloud Free Tier criada
- [ ] Home region definida (ex: `sa-saopaulo-1`)
- [ ] Compartment ID anotado

### 2. Ferramentas Instaladas

```bash
# Terraform
terraform version  # >= 1.0.0

# OCI CLI
oci --version

# PostgreSQL Client (para testes)
psql --version

# Docker
docker --version

# Flutter
flutter doctor
```

### 3. Chaves SSH e API

```bash
# Gerar chave SSH para Compute Instance
ssh-keygen -t rsa -b 4096 -f ~/.ssh/van_escolar_oci -N ""

# Gerar chave API para OCI
mkdir -p ~/.oci
openssl genrsa -out ~/.oci/oci_api_key.pem 2048
chmod 600 ~/.oci/oci_api_key.pem
openssl rsa -pubout -outform DER -in ~/.oci/oci_api_key.pem | openssl md5 -c
```

---

## 🗄️ Passo 1: Criar Autonomous Database

### Opção A: Via OCI Console (Recomendado para iniciantes)

#### 1.1: Acessar Oracle Cloud Console

1. Acesse: https://cloud.oracle.com/
2. Faça login na sua conta
3. Menu → **Oracle Database** → **Autonomous Database**

#### 1.2: Criar Database

1. Clique em **Create autonomous database**
2. Preencha os dados:

**Basic Information:**
```
Compartment: [Seu compartment]
Display name: van-escolar-db
Database name: VANESCOLAR
Workload type: Transaction Processing
Deployment type: Shared Infrastructure
```

**Configuration:**
```
Always Free: ✅ Marcar esta opção
Database version: 19c ou superior
OCPU count: 1
Storage: 20 GB
```

**Admin Credentials:**
```
Choose database administration type: Password
Admin password: [SENHA_FORTE_AQUI]
Confirm password: [REPETIR_SENHA]
```

**Network Access:**
```
✅ Allow secure access from anywhere
```

3. Clique em **Create autonomous database**
4. Aguarde a criação (5-10 minutos)

#### 1.3: Obter Connection Wallet

1. No dashboard do database criado
2. Clique em **DB Connection**
3. Na aba **Wallet**, clique em **Download Wallet**
4. Defina uma senha para o wallet (anote!)
5. Baixe o arquivo ZIP

#### 1.4: Extrair Wallet

```bash
# Criar diretório
mkdir -p ~/wallet_van_escolar

# Extrair ZIP do wallet
unzip ~/Downloads/Wallet_van-escolar.zip -d ~/wallet_van_escolar/

# Verificar arquivos
ls -la ~/wallet_van_escolar/
# Deve conter: cwallet.sso, ewallet.p12, ojdbc.properties, etc.
```

#### 1.5: Obter String de Conexão

1. No dashboard do database
2. Clique em **DB Connection**
3. Copie a string **TPU** (para produção):

```
van_escolar_tp.adb.oraclecloud.com:1522/vanescolar_tp.adb.oraclecloud.com
```

### Opção B: Via Terraform (Automático)

```bash
cd terraform

# Editar terraform.tfvars
nano terraform.tfvars

# Adicionar:
create_autonomous_database = true
adb_display_name = "van-escolar-db"
adb_db_name = "VANESCOLAR"
adb_db_version = "19c"
adb_ocpus = 1
adb_storage_size = 20
adb_admin_password = "SENHA_FORTE_AQUI"

# Executar Terraform
terraform init
terraform plan -out=tfplan
terraform apply tfplan
```

---

## 🔐 Passo 2: Configurar Variáveis de Ambiente

### 2.1: Estrutura de Arquivos

```
python/
├── .env.producao          ← Novo arquivo para produção
├── .env.example
├── requirements.txt
├── Dockerfile
└── app/
    └── config/
        └── settings.py    ← Atualizar para suportar ADB
```

### 2.2: Criar .env.producao

```bash
cd python

# Criar arquivo
nano .env.producao

# Conteúdo:
# Backend Configuration
APP_PORT=8080
DEBUG=false

# Database Configuration (Oracle Autonomous Database)
DB_DRIVER=oracle
DB_HOST=van_escolar_tp.adb.oraclecloud.com
DB_PORT=1522
DB_SERVICE_NAME=vanescolar_tp.adb.oraclecloud.com
DB_USER=ADMIN
DB_PASSWORD=SENHA_FORTE_AQUI
DB_DSN=oracle+cx_oracle://ADMIN:SENHA@van_escolar_tp.adb.oraclecloud.com:1522/vanescolar_tp.adb.oraclecloud.com

# JWT Configuration
JWT_SECRET=GERAR_CHAVE_SECRETA_FORTE_AQUI
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7

# Firebase Configuration
FIREBASE_PROJECT_ID=van-escolar-46ed7
FIREBASE_CREDENTIALS_PATH=/app/firebase-service-account.json

# CORS (em produção, especificar domínios reais)
CORS_ORIGINS=["*"]
```

### 2.3: Gerar JWT Secret Forte

```bash
# Gerar secret aleatória
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Copiar e colar no .env.producao
```

---

## 📦 Passo 3: Atualizar Backend para Oracle

### 3.1: Adicionar Driver Oracle no requirements.txt

```bash
cd python

# Editar requirements.txt
nano requirements.txt

# Adicionar linha:
cx_Oracle>=8.3.0
oracledb>=1.4.0
```

### 3.2: Atualizar settings.py

```python
# python/app/config/settings.py

from pydantic_settings import BaseSettings
from typing import List, Optional
import os

class Settings(BaseSettings):
    # Backend
    app_port: int = 8080
    debug: bool = False
    
    # Database
    db_driver: str = "oracle"  # Mudar de sqlite para oracle
    db_host: Optional[str] = None
    db_port: Optional[int] = 1522
    db_service_name: Optional[str] = None
    db_user: Optional[str] = None
    db_password: Optional[str] = None
    db_dsn: Optional[str] = None
    
    # JWT
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    refresh_token_expire_days: int = 7
    
    # Firebase
    firebase_project_id: str
    firebase_credentials_path: str = "/app/firebase-service-account.json"
    
    # CORS
    cors_origins: List[str] = ["*"]
    
    @property
    def database_url(self) -> str:
        """Retorna URL do banco de dados."""
        if self.db_driver == "oracle":
            if self.db_dsn:
                return f"oracle+oracledb://{self.db_user}:{self.db_password}@{self.db_dsn}"
            return f"oracle+oracledb://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_service_name}"
        elif self.db_driver == "sqlite":
            return f"sqlite:///{self.db_dsn or 'van_escolar.db'}"
        elif self.db_driver == "postgres":
            return f"postgresql+psycopg2://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        else:
            raise ValueError(f"Database driver {self.db_driver} not supported")
    
    class Config:
        env_file = ".env.producao"
        case_sensitive = True

def get_settings() -> Settings:
    return Settings()
```

### 3.3: Atualizar connection.py

```python
# python/app/database/connection.py

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config.settings import get_settings

settings = get_settings()

# Criar engine baseada no driver
if settings.db_driver == "oracle":
    engine = create_engine(
        settings.database_url,
        pool_size=10,
        max_overflow=20,
        pool_recycle=3600,
        pool_pre_ping=True,
    )
elif settings.db_driver == "sqlite":
    engine = create_engine(
        settings.database_url,
        connect_args={"check_same_thread": False}
    )
elif settings.db_driver == "postgres":
    engine = create_engine(
        settings.database_url,
        pool_size=10,
        max_overflow=20,
        pool_recycle=3600,
        pool_pre_ping=True,
    )
else:
    raise ValueError(f"Database driver {settings.db_driver} not supported")

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

### 3.4: Atualizar migrations.py

```python
# python/app/database/migrations.py

from sqlalchemy import text
from sqlalchemy.orm import Session
import logging

logger = logging.getLogger(__name__)

def run_migrations(db: Session, is_oracle: bool = False) -> None:
    """
    Cria tabelas do banco de dados.
    
    Args:
        db: Sessão do banco de dados
        is_oracle: Se True, usa sintaxe Oracle; caso contrário, usa SQLite
    """
    
    # Sequências para Oracle (auto-incremento)
    if is_oracle:
        sequencias = [
            """BEGIN 
                EXECUTE IMMEDIATE 'CREATE SEQUENCE usuarios_seq START WITH 1 INCREMENT BY 1';
            EXCEPTION 
                WHEN OTHERS THEN 
                IF SQLCODE != -955 THEN RAISE; END IF;
            END;""",
            
            """BEGIN 
                EXECUTE IMMEDIATE 'CREATE SEQUENCE empresas_seq START WITH 1 INCREMENT BY 1';
            EXCEPTION 
                WHEN OTHERS THEN 
                IF SQLCODE != -955 THEN RAISE; END IF;
            END;""",
        ]
        
        for seq in sequencias:
            try:
                db.execute(text(seq))
            except Exception as e:
                logger.warning(f"Erro ao criar sequencia: {e}")
    
    # Definição das tabelas (igual ao SQLite, Oracle é compatível)
    queries = [
        """CREATE TABLE usuarios (
            id VARCHAR2(36) PRIMARY KEY,
            email VARCHAR2(255) UNIQUE NOT NULL,
            cpf_cnpj VARCHAR2(20) UNIQUE,
            senha_hash VARCHAR2(255) NOT NULL,
            ativo NUMBER(1) DEFAULT 1,
            tipo_usuario VARCHAR2(50) NOT NULL,
            primeiro_acesso NUMBER(1) DEFAULT 0,
            fcm_token VARCHAR2(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""",
        
        # ... demais tabelas (empresas, motoristas, responsaveis, criancas, vans, etc)
    ]
    
    for query in queries:
        try:
            db.execute(text(query))
            logger.info(f"Tabela criada: {query.split()[2]}")
        except Exception as e:
            if "already exists" not in str(e).lower():
                logger.error(f"Erro ao criar tabela: {e}")
    
    db.commit()
    logger.info("Migrations executadas com sucesso")
```

### 3.5: Atualizar Dockerfile

```dockerfile
# python/Dockerfile

FROM python:3.11-slim

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    libaio1 \
    unzip \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Instalar Oracle Instant Client (necessário para cx_Oracle/oracledb)
RUN wget https://download.oracle.com/otn_software/linux/instantclient/instantclient-basic-linux.x64-21.1.0.0.0.zip \
    && unzip instantclient-basic-linux.x64-21.1.0.0.0.zip \
    && rm instantclient-basic-linux.x64-21.1.0.0.0.zip \
    && mv instantclient_21_1 /opt/oracle/instantclient \
    && ln -s /opt/oracle/instantclient /opt/oracle/instantclient_21_1

# Configurar variáveis de ambiente Oracle
ENV LD_LIBRARY_PATH=/opt/oracle/instantclient:$LD_LIBRARY_PATH
ENV PATH=/opt/oracle/instantclient:$PATH

# Definir diretório de trabalho
WORKDIR /app

# Copiar requirements e instalar dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código da aplicação
COPY . .

# Copiar wallet do Oracle Autonomous Database (se existir)
COPY wallet /app/wallet

# Expor porta
EXPOSE 8080

# Comando para iniciar a aplicação
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

---

## 🐳 Passo 4: Configurar Docker Compose para Produção

```yaml
# python/docker-compose.producao.yml

version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: van_escolar_api
    ports:
      - "8080:8080"
    environment:
      - APP_PORT=8080
      - DEBUG=false
      - DB_DRIVER=oracle
      - DB_HOST=${DB_HOST}
      - DB_PORT=1522
      - DB_SERVICE_NAME=${DB_SERVICE_NAME}
      - DB_USER=${DB_USER}
      - DB_PASSWORD=${DB_PASSWORD}
      - JWT_SECRET=${JWT_SECRET}
      - FIREBASE_PROJECT_ID=${FIREBASE_PROJECT_ID}
      - FIREBASE_CREDENTIALS_PATH=/app/firebase-service-account.json
    volumes:
      - ./firebase-service-account.json:/app/firebase-service-account.json:ro
      - ./wallet:/app/wallet:ro
    restart: unless-stopped
    networks:
      - van_escolar_network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

networks:
  van_escolar_network:
    driver: bridge
```

---

## ☁️ Passo 5: Deploy na Oracle OCI

### 5.1: Copiar Arquivos para Servidor

```bash
# Do seu computador local
cd van-escolar

# Copiar código Python
scp -i ~/.ssh/van_escolar_oci -r python/ opc@<IP_PUBLICO>:/home/opc/van-escolar/

# Copiar Firebase Service Account
scp -i ~/.ssh/van_escolar_oci \
  python/firebase-service-account.json \
  opc@<IP_PUBLICO>:/home/opc/van-escolar/python/

# Copiar Wallet do Oracle (se baixou localmente)
scp -i ~/.ssh/van_escolar_oci -r \
  ~/wallet_van_escolar \
  opc@<IP_PUBLICO>:/home/opc/van-escolar/python/wallet

# Copiar .env.producao
scp -i ~/.ssh/van_escolar_oci \
  python/.env.producao \
  opc@<IP_PUBLICO>:/home/opc/van-escolar/python/
```

### 5.2: Acessar Servidor e Configurar

```bash
# Acessar instância
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Navegar até diretório
cd /home/opc/van-escolar/python

# Definir permissões seguras
chmod 600 .env.producao
chmod 600 firebase-service-account.json
chmod -R 700 wallet

# Instalar Docker Compose (se não tiver)
sudo curl -L "https://github.com/docker/compose/releases/download/v2.24.0/docker-compose-$(uname -s)-$(uname -m)" \
  -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Build e deploy
docker-compose -f docker-compose.producao.yml build
docker-compose -f docker-compose.producao.yml up -d

# Ver logs
docker-compose -f docker-compose.producao.yml logs -f
```

### 5.3: Verificar Conexão com Banco

```bash
# Acessar container
docker exec -it van_escolar_api bash

# Testar conexão Python
python -c "
from app.database.connection import SessionLocal
db = SessionLocal()
try:
    result = db.execute('SELECT 1 FROM DUAL')
    print('✅ Conexão com Oracle Autonomous Database bem-sucedida!')
except Exception as e:
    print(f'❌ Erro: {e}')
finally:
    db.close()
"

# Sair do container
exit
```

### 5.4: Executar Migrations

```bash
# Acessar container
docker exec -it van_escolar_api python -c "
from app.database.connection import SessionLocal
from app.database.migrations import run_migrations

db = SessionLocal()
try:
    run_migrations(db, is_oracle=True)
    print('✅ Migrations executadas com sucesso!')
except Exception as e:
    print(f'❌ Erro nas migrations: {e}')
finally:
    db.close()
"
```

---

## 📱 Passo 6: Build do APK Flutter

### 6.1: Configurar URL da API

```dart
// mobile/van_escolar/lib/core/firebase/firebase_config.dart

// Alterar linha 11 para URL de produção:
static const String apiBaseUrl = 'http://<IP_PUBLICO_OCI>:8080';

// Ou usar domínio (recomendado):
static const String apiBaseUrl = 'https://api.vanescolar.com.br';
```

### 6.2: Build de Produção

```bash
cd mobile/van_escolar

# Limpar build anterior
flutter clean

# Obter dependências
flutter pub get

# Build de release
flutter build apk --release

# APK será gerado em:
# build/app/outputs/flutter-apk/app-release.apk
```

### 6.3: Testar APK

```bash
# Instalar no dispositivo via ADB
adb install build/app/outputs/flutter-apk/app-release.apk

# Ou enviar arquivo APK para teste
# Enviar app-release.apk por email/WhatsApp/Drive
```

---

## 🧪 Passo 7: Testes de Validação

### 7.1: Health Check

```bash
# Testar endpoint
curl http://<IP_PUBLICO_OCI>:8080/health

# Esperado:
# {"status": "healthy", "timestamp": "2024-01-20T10:30:00Z"}
```

### 7.2: Verificar Conexão com Oracle

```bash
# Acessar logs
docker logs van_escolar_api | grep -i oracle

# Esperado:
# ✅ Conexão com Oracle Autonomous Database bem-sucedida!
```

### 7.3: Testar Registro de Usuários

```bash
# Registrar Empresa
curl -X POST http://<IP_PUBLICO_OCI>:8080/api/auth/register/empresa \
  -H "Content-Type: application/json" \
  -d '{
    "email": "empresa@producao.com",
    "senha": "Senha@123",
    "nome": "Empresa Producao LTDA",
    "cnpj": "12.345.678/0001-90"
  }'

# Verificar no banco (opcional)
# Acessar Oracle SQL Developer Web no Console OCI
```

### 7.4: Testar Notificações Push

```bash
# 1. Instalar APK no celular
# 2. Fazer login
# 3. Registrar token FCM

curl -X POST http://<IP_PUBLICO_OCI>:8080/api/notificacoes/register-fcm-token \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN_JWT" \
  -d '{"token": "FCM_TOKEN_DO_DISPOSITIVO"}'

# 4. Enviar notificação de teste
curl -X POST "http://<IP_PUBLICO_OCI>:8080/api/notificacoes/send-test?token=FCM_TOKEN" \
  -H "Authorization: Bearer TOKEN_JWT"

# 5. Verificar se chegou no celular
```

---

## 📊 Monitoramento e Manutenção

### 8.1: Verificar Status

```bash
# Ver containers rodando
docker-compose -f docker-compose.producao.yml ps

# Ver logs em tempo real
docker-compose -f docker-compose.producao.yml logs -f api

# Ver uso de recursos
docker stats van_escolar_api
```

### 8.2: Backup do Autonomous Database

```bash
# No OCI Console:
# 1. Autonomous Database → van-escolar-db
# 2. Clique em "Backups"
# 3. "Create Backup"
# 4. Escolher tipo: Full
# 5. Criar

# Automatizar backup via cron:
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Editar crontab
crontab -e

# Adicionar linha (backup semanal):
0 2 * * 0 /usr/local/bin/oci db autonomous-database create-autonomous-database-backup \
  --autonomous-database-id <OCID_DO_DATABASE> \
  --type FULL
```

### 8.3: Atualizar Aplicação

```bash
# Acessar servidor
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Parar container
cd /home/opc/van-escolar/python
docker-compose -f docker-compose.producao.yml down

# Atualizar código
git pull

# Rebuild e restart
docker-compose -f docker-compose.producao.yml build
docker-compose -f docker-compose.producao.yml up -d

# Ver logs
docker-compose -f docker-compose.producao.yml logs -f
```

---

## 🔐 Configurações de Segurança

### Security Lists no OCI

1. Acesse OCI Console → Networking → VCN
2. Security Lists → Default Security List
3. Adicionar regras de Ingress:

| Porta | Protocolo | Origem | Descrição |
|-------|-----------|--------|-----------|
| 80 | TCP | 0.0.0.0/0 | HTTP |
| 443 | TCP | 0.0.0.0/0 | HTTPS |
| 8080 | TCP | 0.0.0.0/0 | API |
| 22 | TCP | SEU_IP/32 | SSH |

### Firewall no Servidor

```bash
# Acessar servidor
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Configurar iptables (se necessário)
sudo iptables -A INPUT -p tcp --dport 8080 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -s SEU_IP -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 443 -j ACCEPT

# Salvar regras
sudo iptables-save > /etc/iptables/rules.v4
```

---

## 📋 Checklist Final

### Oracle Autonomous Database

- [ ] Database criado no OCI Console
- [ ] Wallet baixado e extraído
- [ ] String de conexão anotada
- [ ] Senha do ADMIN salva em local seguro
- [ ] Security List configurada (porta 1522)

### Backend (Compute Instance)

- [ ] Instância OCI criada e acessível
- [ ] Docker instalado
- [ ] Código copiado para servidor
- [ ] `.env.producao` configurado
- [ ] `firebase-service-account.json` copiado
- [ ] Wallet do Oracle copiado
- [ ] Docker Compose configurado
- [ ] Container rodando
- [ ] Health check respondendo
- [ ] Migrations executadas

### Mobile (Flutter)

- [ ] URL da API atualizada
- [ ] Keystore gerado
- [ ] build.gradle configurado
- [ ] APK gerado (`flutter build apk --release`)
- [ ] APK testado em dispositivo
- [ ] Notificações funcionando

### Testes

- [ ] Health check: `/health`
- [ ] Conexão com Oracle validada
- [ ] Registro de usuários
- [ ] Login e token
- [ ] Pré-cadastro
- [ ] Notificações push
- [ ] Todos os perfis testados

---

## 🐛 Troubleshooting

### Problema: Erro de Conexão com Oracle

```bash
# Verificar credenciais
docker exec van_escolar_api env | grep DB_

# Testar conexão manual
docker exec -it van_escolar_api python -c "
import oracledb
try:
    conn = oracledb.connect(
        user='ADMIN',
        password='SENHA',
        dsn='van_escolar_tp.adb.oraclecloud.com:1522/vanescolar_tp.adb.oraclecloud.com'
    )
    print('✅ Conexão OK!')
except Exception as e:
    print(f'❌ Erro: {e}')
"
```

### Problema: Container não inicia

```bash
# Ver logs
docker logs van_escolar_api

# Verificar se porta está em uso
netstat -tlnp | grep 8080

# Reiniciar container
docker-compose -f docker-compose.producao.yml restart api
```

### Problema: APK não conecta

```bash
# 1. Verificar URL no código
grep "apiBaseUrl" mobile/van_escolar/lib/core/firebase/firebase_config.dart

# 2. Testar do celular
# Usar app de teste de API

# 3. Verificar Security Lists no OCI
# Liberar porta 8080

# 4. Verificar firewall
sudo iptables -L -n | grep 8080
```

---

**Status:** ✅ **Guia Completo com Oracle Autonomous Database**  
**Versão:** 1.0.0  
**Data:** Março 2026  
**Custo:** $0/mês (Always Free)
