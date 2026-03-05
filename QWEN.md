# Van Escolar - Projeto de Transporte Escolar

## 📋 Visão Geral

**Van Escolar** é uma plataforma completa de gerenciamento de transporte escolar que conecta **empresas**, **motoristas** e **responsáveis** de crianças. O projeto consiste em uma API backend Python/FastAPI e um aplicativo mobile Flutter.

### Arquitetura

```
van-escolar/
├── python/           # Backend API (FastAPI + SQLAlchemy)
├── mobile/           # Mobile App (Flutter)
├── terraform/        # Infraestrutura OCI (Terraform)
└── mobile/           # App Flutter (iOS/Android)
```

## 🛠️ Stack Tecnológico

### Backend (Python)
- **Framework**: FastAPI 0.109+
- **Database**: SQLAlchemy 2.0+ (SQLite/PostgreSQL)
- **Auth**: JWT (python-jose) + bcrypt
- **Notificações**: Firebase Cloud Messaging (firebase-admin 6.4+)
- **Validação**: Pydantic 2.5+

### Mobile (Flutter)
- **Framework**: Flutter 3.x + Dart
- **State Management**: Riverpod 2.6+
- **Routing**: GoRouter 17.1+
- **HTTP Client**: Dio 5.9+
- **Firebase**: Core, Messaging, Auth
- **Secure Storage**: flutter_secure_storage

### Infraestrutura
- **IaC**: Terraform
- **Cloud**: Oracle Cloud Infrastructure (OCI) Free Tier
- **Container**: Docker + Docker Compose
- **Web Server**: Nginx

## 🚀 Comandos Principais

### Backend Python

```bash
# Instalar dependências
cd python
pip install -r requirements.txt

# Configurar ambiente
cp .env.example .env
# Editar .env com suas configurações

# Rodar API (desenvolvimento)
python -m uvicorn app.main:app --reload --port 8000

# Rodar API (produção)
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8080

# Testes
pip install pytest pytest-asyncio httpx
pytest

# Docker
docker build -f Dockerfile -t van-escolar-api .
docker run -p 8080:8080 --env-file .env van-escolar-api
```

### Mobile Flutter

```bash
# Navegar para diretório do mobile
cd mobile/van_escolar

# Instalar dependências
flutter pub get

# Rodar (desenvolvimento)
flutter run

# Build Android
flutter build apk --release
flutter build appbundle --release

# Build iOS
flutter build ios --release

# Testes
flutter test
flutter analyze

# Code generation (se usar freezed/json_serializable)
flutter pub run build_runner build --delete-conflicting-outputs
```

### Terraform (OCI Deploy)

```bash
cd terraform

# Setup inicial (gera chaves SSH e OCI API keys)
chmod +x setup.sh
./setup.sh

# Inicializar Terraform
terraform init

# Planejar deploy
terraform plan -out=tfplan

# Aplicar deploy
terraform apply tfplan

# Ver outputs
terraform output
terraform output instance_public_ip

# Destruir infraestrutura
terraform destroy
```

## 📁 Estrutura de Diretórios

### Backend (`python/`)

```
python/
├── app/
│   ├── config/           # Configurações (settings.py)
│   ├── database/         # Connection, migrations
│   ├── models/           # SQLAlchemy models
│   │   ├── auth_models.py      # Usuario, Perfil, RefreshToken
│   │   ├── domain_models.py    # Empresa, Motorista, Responsavel, Crianca, Van
│   │   └── notificacao_models.py
│   ├── repositories/     # Repositórios de dados
│   │   ├── auth_repositories.py
│   │   └── domain_repositories.py
│   ├── routes/           # Endpoints FastAPI
│   │   ├── auth_routes.py      # Login, registro, pré-cadastro
│   │   ├── empresa_routes.py
│   │   ├── motorista_routes.py
│   │   ├── responsavel_routes.py
│   │   ├── usuario_routes.py
│   │   └── notification_routes.py
│   ├── schemas/          # Pydantic schemas
│   │   ├── auth_schemas.py
│   │   ├── domain_schemas.py
│   │   └── notificacao_schemas.py
│   ├── services/         # Services / Use Cases
│   │   ├── auth_usecase.py
│   │   ├── empresa_usecase.py
│   │   ├── motorista_usecase.py
│   │   ├── responsavel_usecase.py
│   │   ├── firebase_service.py
│   │   └── notification_service.py
│   └── main.py           # Entry point
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

### Mobile (`mobile/van_escolar/`)

```
mobile/van_escolar/
├── lib/
│   ├── application/
│   │   ├── providers/          # Riverpod providers
│   │   │   ├── auth_provider.dart
│   │   │   ├── pre_cadastro_provider.dart
│   │   │   └── service_locator.dart
│   │   └── router/
│   │       └── app_router.dart
│   ├── core/
│   │   ├── errors/             # Error handling
│   │   ├── theme/              # App theme
│   │   ├── network/            # API client
│   │   ├── storage/            # Local storage
│   │   └── firebase/           # Firebase config
│   ├── data/
│   │   ├── datasources/        # Remote datasources
│   │   ├── models/             # Data models
│   │   ├── repositories/       # Repository implementations
│   │   └── services/           # API services
│   ├── domain/
│   │   ├── entities/           # Domain entities
│   │   ├── models/             # Domain models
│   │   │   └── pre_cadastro_model.dart
│   │   └── repositories/       # Repository interfaces
│   └── presentation/
│       ├── features/
│       │   ├── auth/           # Login, registro
│       │   ├── empresa/        # Empresa home, pré-cadastro
│       │   ├── motorista/      # Motorista home
│       │   ├── responsavel/    # Responsavel home
│       │   └── common/         # Common screens (notifications)
│       └── common/             # Shared widgets
│   └── main.dart
├── pubspec.yaml
└── test/
```

### Terraform (`terraform/`)

```
terraform/
├── modules/
│   ├── vcn/              # VCN, subnets, gateways
│   ├── compute/          # Compute instance (ARM A1)
│   └── database/         # Database setup
├── main.tf
├── providers.tf
├── terraform.tfvars.example
├── setup.sh
├── DEPLOY.md
└── README.md
```

## 🔐 Endpoints da API

### Autenticação

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| POST | `/api/auth/register` | Registrar usuário | ❌ |
| POST | `/api/auth/register/empresa` | Registrar empresa | ❌ |
| POST | `/api/auth/register/responsavel` | Registrar responsável | ❌ |
| POST | `/api/auth/register/motorista` | Registrar motorista | ❌ |
| POST | `/api/auth/login` | Login (email/CPF/CNPJ) | ❌ |
| POST | `/api/auth/refresh` | Renovar token | ❌ |
| POST | `/api/auth/change-password` | Trocar senha (1º acesso) | ✅ |
| GET | `/api/auth/me` | Perfil do usuário | ✅ |
| POST | `/api/auth/empresa/{id}/pre-cadastro/motorista` | Pré-cadastrar motorista | ✅ (Empresa) |
| POST | `/api/auth/empresa/{id}/pre-cadastro/responsavel` | Pré-cadastrar responsável | ✅ (Empresa) |

### Responsável

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/responsaveis/` | Cadastrar responsável |
| POST | `/api/responsaveis/{id}/criancas` | Cadastrar criança |
| GET | `/api/responsaveis/{id}/criancas` | Listar crianças |
| POST | `/api/responsaveis/{id}/criancas/{criancaId}/cancelar-dia` | Cancelar dia |
| GET | `/api/responsaveis/{id}/criancas/{criancaId}/van` | Obter van |

### Motorista

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/motoristas/{id}/van/criancas?van_id={van_id}` | Listar crianças da van |
| POST | `/api/motoristas/{id}/notificacoes/busca` | Notificar busca |
| POST | `/api/motoristas/{id}/notificacoes/entrega` | Notificar entrega |
| POST | `/api/motoristas/{id}/notificacoes/imprevisto` | Notificar imprevisto |

### Empresa

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/empresas/{id}/vans` | Cadastrar van |
| GET | `/api/empresas/{id}/vans` | Listar vans |
| POST | `/api/empresas/{id}/vans/{vanId}/motorista` | Vincular motorista |
| POST | `/api/empresas/{id}/vans/{vanId}/criancas` | Vincular criança |
| GET | `/api/empresas/{id}/criancas/sem-van` | Listar crianças sem van |

### Notificações

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/usuarios/{id}/notificacoes` | Listar notificações |
| POST | `/api/usuarios/{id}/notificacoes/{notifId}/ler` | Marcar como lida |
| POST | `/api/notificacoes/register-fcm-token` | Registrar token FCM |
| POST | `/api/notificacoes/send-test?token={token}` | Enviar teste |

## 🔑 Fluxos Principais

### 1. Pré-Cadastro (Empresa)

```
1. Empresa faz login
   ↓
2. Acessa "Pré-Cadastro de Usuários"
   ↓
3. Escolhe: Motorista ou Responsável
   ↓
4. Preenche dados (nome, CPF, telefone, etc.)
   ↓
5. Sistema cria usuário com:
   - Login: CPF
   - Senha: "Senha@123"
   - primeiro_acesso: true
   ↓
6. Exibe credenciais para empresa
   ↓
7. Empresa entrega credenciais ao usuário
```

### 2. Primeiro Acesso (Motorista/Responsável)

```
1. Usuário recebe credenciais (CPF + Senha@123)
   ↓
2. Faz login no app
   ↓
3. Sistema detecta primeiro_acesso: true
   ↓
4. Redireciona para tela de troca de senha
   ↓
5. Usuário define nova senha (mínimo 8 caracteres)
   ↓
6. Sistema atualiza senha e define primeiro_acesso: false
   ↓
7. Usuário faz login normalmente com nova senha
```

### 3. Notificação Push (FCM)

```
1. Motorista notifica "busca" ou "entrega"
   ↓
2. Backend salva notificação no banco
   ↓
3. Firebase Service envia push notification
   ↓
4. Responsável recebe no celular
   ↓
5. Notificação aparece na lista do app
```

## 📊 Modelos de Dados

### Usuario (Auth)
```python
class Usuario:
    id: str (UUID)
    email: str (unique)
    cpf_cnpj: str (unique, nullable)
    senha_hash: str
    ativo: bool
    tipo_usuario: str (empresa, responsavel, motorista)
    primeiro_acesso: bool
    created_at: datetime
    updated_at: datetime
```

### Perfil
```python
class Perfil:
    id: str
    usuario_id: str (FK)
    empresa_id: str (nullable)
    motorista_id: str (nullable)
    responsavel_id: str (nullable)
```

### Empresa
```python
class Empresa:
    id: str
    nome: str
    cnpj: str (unique)
    email: str
    telefone: str
    endereco_completo: str
    ativa: bool
```

### Motorista
```python
class Motorista:
    id: str
    nome: str
    cpf: str (unique)
    cnh: str
    telefone: str
    ativo: bool
    empresa_id: str (FK)
```

### Responsavel
```python
class Responsavel:
    id: str
    nome: str
    cpf: str (unique)
    telefone: str
    email: str
    ativo: bool
```

### Crianca
```python
class Crianca:
    id: str
    nome: str
    data_nascimento: date
    escola: str
    serie: str
    responsavel_principal_id: str (FK)
    ativa: bool
```

### Van
```python
class Van:
    id: str
    placa: str
    modelo: str
    cor: str
    capacidade: int
    empresa_id: str (FK)
    motorista_id: str (FK, nullable)
    ativa: bool
```

## 🔧 Variáveis de Ambiente

### Backend (`.env`)

```env
APP_PORT=8080
DB_DRIVER=sqlite  # ou postgres
DB_DSN=van_escolar.db
DB_PASSWORD=mudar_em_producao
JWT_SECRET=chave-secreta-muito-forte-mude-aqui
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7
```

### Mobile (não usa .env, usa flavors ou constants)

## 📝 Convenções de Desenvolvimento

### Backend

- **Imports**: Organizados por camadas (config, database, models, repositories, routes, schemas, services)
- **Endpoints**: Prefixo `/api` + recurso + ação
- **Schemas**: Sufixo `Request` para input, `Response` para output
- **Services**: Sufixo `UseCase` ou `Service`
- **Exceptions**: Classes específicas para cada erro de negócio

### Mobile

- **Providers**: Riverpod para state management
- **Routing**: GoRouter com named routes
- **Models**: `freezed` para uniões, `json_serializable` para JSON
- **Widgets**: Separar widgets comuns em `presentation/common`
- **Features**: Organizar por feature (auth, empresa, motorista, responsavel)

### Terraform

- **Modules**: Separar por recurso (vcn, compute, database)
- **Variables**: Usar `terraform.tfvars` para valores
- **Outputs**: Exportar IPs, URLs, connection strings
- **State**: Manter state file seguro (remote state em produção)

## 🧪 Testes

### Backend

```bash
# Instalar dependencies de teste
pip install pytest pytest-asyncio httpx

# Rodar testes
pytest

# Com coverage
pytest --cov=app

# Testes específicos
pytest tests/test_auth.py -v
```

### Mobile

```bash
# Testes unitários
flutter test

# Análise estática
flutter analyze

# Testes de widget
flutter test test/widgets/

# Testes de integração (requer emulador)
flutter test integration_test/
```

## 📚 Documentação

### Backend
- `python/README.md` - Guia principal
- `python/API_README.md` - Guia rápido de API
- `python/SWAGGER_API.md` - Documentação completa dos endpoints
- `python/AUTENTICACAO_SWAGGER.md` - Guia de autenticação no Swagger
- `python/NOVOS_ENDPOINTS.md` - Novos endpoints (CPF/CNPJ, pré-cadastro)
- `python/DOCUMENTACAO.md` - Resumo da documentação

### Mobile
- `mobile/van_escolar/PRE_CADASTRO_README.md` - Funcionalidade de pré-cadastro

### Terraform
- `terraform/README.md` - Guia de deploy
- `terraform/DEPLOY.md` - Instruções detalhadas de deploy na OCI

## 🌐 URLs Úteis

### Desenvolvimento Local
- **API Swagger**: http://localhost:8000/docs
- **API ReDoc**: http://localhost:8000/redoc
- **API Health**: http://localhost:8000/health

### Produção (OCI)
- **API URL**: `http://<instance-public-ip>/`
- **Swagger**: `http://<instance-public-ip>/docs`

## 🐛 Troubleshooting Comum

### Backend não inicia
```bash
# Verificar porta em uso
netstat -tlnp | grep 8080

# Verificar logs
python -m uvicorn app.main:app --reload --port 8000

# Reinstalar dependências
pip install -r requirements.txt --upgrade
```

### Mobile não conecta na API
```bash
# Verificar se API está rodando
curl http://localhost:8000/health

# Emulador Android usa 10.0.2.2 para localhost
# iOS Simulator usa localhost mesmo

# Verificar CORS no backend
# app/main.py: allow_origins=["*"] (dev) ou domínios específicos (prod)
```

### Terraform falha
```bash
# Verificar credenciais OCI
cat ~/.oci/config

# Verificar quotas
terraform plan

# Refresh state
terraform apply -refresh-only
```

## 💰 Custos (OCI Free Tier)

Todos os recursos estão dentro do **Oracle Cloud Free Tier**:

- **Compute ARM Ampere**: 2 OCPUs + 12GB RAM (grátis até 4 OCPUs + 24GB)
- **VCN + Gateways**: Gratuito
- **Public IP**: Gratuito para instâncias Always Free
- **Armazenamento**: 50GB (grátis até 200GB total)

**Custo estimado: $0/mês**

## 📞 Suporte

Para dúvidas ou issues:
1. Verificar documentação no `python/docs/` ou `mobile/van_escolar/`
2. Checar logs da aplicação
3. Testar endpoints via Swagger UI
4. Verificar se variáveis de ambiente estão corretas

---

**Versão do Projeto**: 1.1.0  
**Última Atualização**: Março 2026  
**Status**: ✅ Funcional (Backend + Mobile + Infra)
