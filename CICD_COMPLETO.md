# 🔄 CI/CD Pipeline - Van Escolar

## 📋 Visão Geral

Pipeline de CI/CD completamente automatizado para:
1. **Build e testes** do backend e mobile
2. **Deploy de infraestrutura** com Terraform na Oracle OCI
3. **Deploy da aplicação** backend na Compute Instance
4. **Build do APK** Flutter
5. **Notificações** de status do deploy

---

## 🏗️ Arquitetura do Pipeline

```
┌─────────────────┐
│  GitHub Push    │
│  ou Pull Request│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  GitHub Actions │
│  Workflow       │
└────────┬────────┘
         │
         ├─────────────────┬─────────────────┐
         │                 │                 │
         ▼                 ▼                 ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────┐
│  Backend        │ │  Mobile     │ │  Infra      │
│  (Test + Build) │ │  (Build)    │ │  (Terraform)│
└────────┬────────┘ └──────┬──────┘ └──────┬──────┘
         │                 │                 │
         │                 │                 ▼
         │                 │        ┌─────────────┐
         │                 │        │  Oracle OCI │
         │                 │        │  Deploy     │
         │                 │        └─────────────┘
         ▼                 ▼
┌─────────────────┐ ┌─────────────┐
│  Docker Hub     │ │  APK        │
│  (Push Image)   │ │  (Release)  │
└─────────────────┘ └─────────────┘
```

---

## 📁 Estrutura de Arquivos

```
van-escolar/
├── .github/
│   └── workflows/
│       ├── ci-backend.yml       ← CI/CD Backend
│       ├── ci-mobile.yml        ← CI/CD Mobile
│       ├── cd-infra.yml         ← CD Infraestrutura
│       └── cd-deploy.yml        ← CD Deploy Aplicação
│
├── terraform/
│   ├── .github/
│   │   └── workflows/
│   │       └── terraform.yml    ← Terraform Cloud
│   ├── environments/
│   │   ├── dev/
│   │   │   ├── main.tf
│   │   │   ├── variables.tf
│   │   │   └── outputs.tf
│   │   └── prod/
│   │       ├── main.tf
│   │       ├── variables.tf
│   │       └── outputs.tf
│   ├── modules/
│   │   ├── vcn/
│   │   ├── compute/
│   │   └── database/
│   └── scripts/
│       └── deploy.sh
│
├── python/
│   └── .github/
│       └── workflows/
│           └── python-ci.yml
│
└── mobile/van_escolar/
    └── .github/
        └── workflows/
            └── flutter-ci.yml
```

---

## 🔧 Configuração de Secrets no GitHub

### 1. Oracle Cloud Credentials

No GitHub: **Settings → Secrets and variables → Actions**

Adicionar os seguintes secrets:

```bash
# Oracle Cloud Authentication
OCI_USER_OCID=ocid1.user.oc1..xxxxx
OCI_TENANCY_OCID=ocid1.tenancy.oc1..xxxxx
OCI_FINGERPRINT=xx:xx:xx:xx:xx:xx:xx:xx
OCI_REGION=sa-saopaulo-1
OCI_PRIVATE_KEY=<conteúdo da chave privada OCI>

# Docker Hub (para push de imagens)
DOCKERHUB_USERNAME=seu-usuario
DOCKERHUB_TOKEN=seu-token

# Firebase (para notificações)
FIREBASE_PROJECT_ID=van-escolar-46ed7
FIREBASE_SERVICE_ACCOUNT=<conteúdo do firebase-service-account.json>

# Variáveis de Ambiente
JWT_SECRET=gerar-chave-secreta-forte
DB_PASSWORD=senha-forte-do-banco
ADMIN_EMAIL=admin@vanescolar.com
```

### 2. Como Gerar Secrets

#### OCI Private Key
```bash
# Gerar chave
openssl genrsa -out oci_api_key.pem 2048

# Converter para formato PEM (sem senha)
openssl rsa -in oci_api_key.pem -outform PEM -out oci_api_key_pem.pem

# Copiar conteúdo
cat oci_api_key_pem.pem

# Adicionar no GitHub como secret: OCI_PRIVATE_KEY
```

#### Docker Hub Token
```bash
# Acessar: https://hub.docker.com/settings/security
# Criar novo access token
# Copiar e adicionar como secret: DOCKERHUB_TOKEN
```

#### JWT Secret
```bash
# Gerar secret aleatória
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Adicionar como secret: JWT_SECRET
```

---

## 📄 Workflow 1: CI Backend (Testes e Build)

**Arquivo:** `.github/workflows/ci-backend.yml`

```yaml
name: CI - Backend Python

on:
  push:
    branches: [ main, develop ]
    paths:
      - 'python/**'
      - '.github/workflows/ci-backend.yml'
  pull_request:
    branches: [ main, develop ]
    paths:
      - 'python/**'

env:
  PYTHON_VERSION: '3.11'

jobs:
  lint:
    name: Lint & Format
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}

      - name: Install dependencies
        working-directory: ./python
        run: |
          python -m pip install --upgrade pip
          pip install flake8 black mypy

      - name: Run flake8
        working-directory: ./python
        run: flake8 app --count --select=E9,F63,F7,F82 --show-source --statistics

      - name: Run black
        working-directory: ./python
        run: black --check app

      - name: Run mypy
        working-directory: ./python
        run: mypy app --ignore-missing-imports

  test:
    name: Tests
    runs-on: ubuntu-latest
    needs: lint
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}

      - name: Install dependencies
        working-directory: ./python
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest pytest-cov pytest-asyncio httpx

      - name: Run tests
        working-directory: ./python
        run: |
          pytest --cov=app --cov-report=xml --cov-report=html

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./python/coverage.xml
          flags: backend

  build:
    name: Build Docker Image
    runs-on: ubuntu-latest
    needs: test
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Login to Docker Hub
        uses: docker/login-action@v3
        with:
          username: ${{ secrets.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          context: ./python
          file: ./python/Dockerfile.producao
          push: true
          tags: |
            ${{ secrets.DOCKERHUB_USERNAME }}/van-escolar-api:latest
            ${{ secrets.DOCKERHUB_USERNAME }}/van-escolar-api:${{ github.sha }}
          cache-from: type=registry,ref=${{ secrets.DOCKERHUB_USERNAME }}/van-escolar-api:buildcache
          cache-to: type=registry,ref=${{ secrets.DOCKERHUB_USERNAME }}/van-escolar-api:buildcache,mode=max

  notify:
    name: Notify Status
    runs-on: ubuntu-latest
    needs: [lint, test, build]
    if: always()
    steps:
      - name: Send notification
        run: |
          if [ "${{ needs.build.result }}" == "success" ]; then
            echo "✅ Backend CI/CD succeeded!"
          else
            echo "❌ Backend CI/CD failed!"
            exit 1
          fi
```

---

## 📄 Workflow 2: CI Mobile (Build APK)

**Arquivo:** `.github/workflows/ci-mobile.yml`

```yaml
name: CI - Mobile Flutter

on:
  push:
    branches: [ main, develop ]
    paths:
      - 'mobile/**'
      - '.github/workflows/ci-mobile.yml'
  pull_request:
    branches: [ main, develop ]
    paths:
      - 'mobile/**'

env:
  FLUTTER_VERSION: '3.19.0'

jobs:
  analyze:
    name: Analyze & Format
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: ${{ env.FLUTTER_VERSION }}
          channel: stable

      - name: Install dependencies
        working-directory: ./mobile/van_escolar
        run: flutter pub get

      - name: Run flutter analyze
        working-directory: ./mobile/van_escolar
        run: flutter analyze

      - name: Run dart format
        working-directory: ./mobile/van_escolar
        run: dart format --set-exit-if-changed lib

  test:
    name: Tests
    runs-on: ubuntu-latest
    needs: analyze
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: ${{ env.FLUTTER_VERSION }}

      - name: Install dependencies
        working-directory: ./mobile/van_escolar
        run: flutter pub get

      - name: Run tests
        working-directory: ./mobile/van_escolar
        run: flutter test --coverage

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./mobile/van_escolar/coverage/lcov.info
          flags: mobile

  build-apk:
    name: Build APK
    runs-on: ubuntu-latest
    needs: test
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: ${{ env.FLUTTER_VERSION }}

      - name: Set up Java
        uses: actions/setup-java@v4
        with:
          java-version: '17'
          distribution: 'temurin'

      - name: Install dependencies
        working-directory: ./mobile/van_escolar
        run: flutter pub get

      - name: Decode keystore
        working-directory: ./mobile/van_escolar/android
        env:
          KEYSTORE_BASE64: ${{ secrets.ANDROID_KEYSTORE_BASE64 }}
        run: |
          echo $KEYSTORE_BASE64 | base64 --decode > van_escolar.keystore

      - name: Build APK
        working-directory: ./mobile/van_escolar
        env:
          API_URL: ${{ secrets.PRODUCTION_API_URL }}
        run: |
          flutter build apk --release \
            --dart-define=API_URL=$API_URL \
            --build-number=${{ github.run_number }}

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: app-release
          path: ./mobile/van_escolar/build/app/outputs/flutter-apk/app-release.apk

      - name: Create Release
        uses: softprops/action-gh-release@v1
        with:
          tag_name: v1.0.${{ github.run_number }}
          name: Release v1.0.${{ github.run_number }}
          files: ./mobile/van_escolar/build/app/outputs/flutter-apk/app-release.apk
          generate_release_notes: true
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

  notify:
    name: Notify Status
    runs-on: ubuntu-latest
    needs: [analyze, test, build-apk]
    if: always()
    steps:
      - name: Send notification
        run: |
          if [ "${{ needs.build-apk.result }}" == "success" ]; then
            echo "✅ Mobile CI/CD succeeded!"
            echo "APK disponível em: https://github.com/${{ github.repository }}/releases"
          else
            echo "❌ Mobile CI/CD failed!"
            exit 1
          fi
```

---

## 📄 Workflow 3: CD Infraestrutura (Terraform)

**Arquivo:** `.github/workflows/cd-infra.yml`

```yaml
name: CD - Infraestrutura Terraform

on:
  push:
    branches: [ main ]
    paths:
      - 'terraform/**'
      - '.github/workflows/cd-infra.yml'
  pull_request:
    branches: [ main ]
    paths:
      - 'terraform/**'

env:
  TF_VERSION: '1.6.0'
  TF_IN_AUTOMATION: true

jobs:
  validate:
    name: Validate Terraform
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: ./terraform
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: ${{ env.TF_VERSION }}

      - name: Terraform Format Check
        run: terraform fmt -check -recursive

      - name: Terraform Init
        run: terraform init -backend-config="bucket=van-escolar-tfstate"

      - name: Terraform Validate
        run: terraform validate -no-color

  plan:
    name: Terraform Plan
    runs-on: ubuntu-latest
    needs: validate
    environment: production
    defaults:
      run:
        working-directory: ./terraform
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: ${{ env.TF_VERSION }}

      - name: Configure OCI Credentials
        run: |
          mkdir -p ~/.oci
          echo "${{ secrets.OCI_PRIVATE_KEY }}" > ~/.oci/oci_api_key.pem
          chmod 600 ~/.oci/oci_api_key.pem
          
          cat > ~/.oci/config << EOF
          [DEFAULT]
          user=${{ secrets.OCI_USER_OCID }}
          fingerprint=${{ secrets.OCI_FINGERPRINT }}
          key_file=~/.oci/oci_api_key.pem
          tenancy=${{ secrets.OCI_TENANCY_OCID }}
          region=${{ secrets.OCI_REGION }}
          EOF

      - name: Terraform Init
        run: terraform init -backend-config="bucket=van-escolar-tfstate"

      - name: Terraform Plan
        run: terraform plan -out=tfplan -no-color
        env:
          TF_VAR_compartment_id: ${{ secrets.OCI_COMPARTMENT_OCID }}
          TF_VAR_jwt_secret: ${{ secrets.JWT_SECRET }}
          TF_VAR_db_password: ${{ secrets.DB_PASSWORD }}

      - name: Upload Plan
        uses: actions/upload-artifact@v4
        with:
          name: tfplan
          path: ./terraform/tfplan

  apply:
    name: Terraform Apply
    runs-on: ubuntu-latest
    needs: plan
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    environment: production
    defaults:
      run:
        working-directory: ./terraform
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: ${{ env.TF_VERSION }}

      - name: Configure OCI Credentials
        run: |
          mkdir -p ~/.oci
          echo "${{ secrets.OCI_PRIVATE_KEY }}" > ~/.oci/oci_api_key.pem
          chmod 600 ~/.oci/oci_api_key.pem
          
          cat > ~/.oci/config << EOF
          [DEFAULT]
          user=${{ secrets.OCI_USER_OCID }}
          fingerprint=${{ secrets.OCI_FINGERPRINT }}
          key_file=~/.oci/oci_api_key.pem
          tenancy=${{ secrets.OCI_TENANCY_OCID }}
          region=${{ secrets.OCI_REGION }}
          EOF

      - name: Download Plan
        uses: actions/download-artifact@v4
        with:
          name: tfplan
          path: ./terraform

      - name: Terraform Init
        run: terraform init -backend-config="bucket=van-escolar-tfstate"

      - name: Terraform Apply
        run: terraform apply -auto-approve tfplan
        env:
          TF_VAR_compartment_id: ${{ secrets.OCI_COMPARTMENT_OCID }}
          TF_VAR_jwt_secret: ${{ secrets.JWT_SECRET }}
          TF_VAR_db_password: ${{ secrets.DB_PASSWORD }}

      - name: Upload Outputs
        uses: actions/upload-artifact@v4
        with:
          name: tf-outputs
          path: ./terraform/outputs.json

      - name: Send Notification
        run: |
          echo "✅ Infraestrutura deployada com sucesso!"
          echo "IP Público: $(terraform output -raw instance_public_ip)"
```

---

## 📄 Workflow 4: CD Deploy Aplicação

**Arquivo:** `.github/workflows/cd-deploy.yml`

```yaml
name: CD - Deploy Aplicação

on:
  workflow_run:
    workflows: ["CD - Infraestrutura Terraform"]
    types:
      - completed
  workflow_dispatch:
    inputs:
      environment:
        description: 'Environment to deploy'
        required: true
        default: 'production'
        type: choice
        options:
          - production
          - staging

env:
  DOCKER_IMAGE: ${{ secrets.DOCKERHUB_USERNAME }}/van-escolar-api

jobs:
  deploy:
    name: Deploy to OCI
    runs-on: ubuntu-latest
    if: ${{ github.event.workflow_run.conclusion == 'success' || github.event_name == 'workflow_dispatch' }}
    environment: production
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Configure SSH
        run: |
          mkdir -p ~/.ssh
          echo "${{ secrets.OCI_SSH_PRIVATE_KEY }}" > ~/.ssh/van_escolar_key
          chmod 600 ~/.ssh/van_escolar_key
          ssh-keyscan -H ${{ secrets.OCI_INSTANCE_IP }} >> ~/.ssh/known_hosts

      - name: Get Terraform Outputs
        uses: actions/download-artifact@v4
        with:
          name: tf-outputs
          path: ./tf-outputs
        if: github.event_name == 'workflow_run'

      - name: Set Instance IP
        run: |
          if [ "${{ github.event_name }}" == "workflow_run" ]; then
            INSTANCE_IP=$(cat ./tf-outputs/instance_public_ip.json | jq -r '.value')
          else
            INSTANCE_IP="${{ secrets.OCI_INSTANCE_IP }}"
          fi
          echo "INSTANCE_IP=$INSTANCE_IP" >> $GITHUB_ENV

      - name: Deploy Application
        uses: appleboy/ssh-action@master
        with:
          host: ${{ env.INSTANCE_IP }}
          username: opc
          key: ${{ secrets.OCI_SSH_PRIVATE_KEY }}
          script: |
            cd /home/opc/van-escolar/python
            
            # Pull latest code
            git pull origin main
            
            # Copy environment files
            echo "${{ secrets.ENV_PRODUCAO }}" > .env.producao
            echo "${{ secrets.FIREBASE_SERVICE_ACCOUNT }}" | base64 -d > firebase-service-account.json
            
            # Stop old containers
            docker-compose -f docker-compose.producao.yml down
            
            # Build and start new containers
            docker-compose -f docker-compose.producao.yml build --no-cache
            docker-compose -f docker-compose.producao.yml up -d
            
            # Wait for health check
            echo "Waiting for application to be healthy..."
            for i in {1..30}; do
              if curl -f http://localhost:8080/health > /dev/null 2>&1; then
                echo "✅ Application is healthy!"
                exit 0
              fi
              sleep 5
            done
            
            echo "❌ Application failed to start!"
            docker-compose logs api
            exit 1

      - name: Run Migrations
        uses: appleboy/ssh-action@master
        with:
          host: ${{ env.INSTANCE_IP }}
          username: opc
          key: ${{ secrets.OCI_SSH_PRIVATE_KEY }}
          script: |
            cd /home/opc/van-escolar/python
            docker exec van_escolar_api python -c "from app.database.connection import init_db; init_db()"

      - name: Verify Deployment
        run: |
          echo "Verifying deployment at http://${{ env.INSTANCE_IP }}:8080"
          curl -f http://${{ env.INSTANCE_IP }}:8080/health || exit 1

      - name: Send Notification
        run: |
          echo "✅ Deploy realizado com sucesso!"
          echo "API disponível em: http://${{ env.INSTANCE_IP }}:8080"
          echo "Swagger UI: http://${{ env.INSTANCE_IP }}:8080/docs"
```

---

## 🔧 Scripts de Automação

### Script de Deploy (`terraform/scripts/deploy.sh`)

```bash
#!/bin/bash
set -e

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}==================================${NC}"
echo -e "${GREEN}Van Escolar - Deploy Automático${NC}"
echo -e "${GREEN}==================================${NC}"

# Verificar se está na branch main
if [ "$(git rev-parse --abbrev-ref HEAD)" != "main" ]; then
    echo -e "${RED}Erro: Deploy só pode ser feito da branch main${NC}"
    exit 1
fi

# Fazer pull das últimas mudanças
echo -e "${YELLOW}Atualizando código...${NC}"
git pull origin main

# Configurar OCI
echo -e "${YELLOW}Configurando OCI...${NC}"
mkdir -p ~/.oci
echo "$OCI_PRIVATE_KEY" > ~/.oci/oci_api_key.pem
chmod 600 ~/.oci/oci_api_key.pem

cat > ~/.oci/config << EOF
[DEFAULT]
user=$OCI_USER_OCID
fingerprint=$OCI_FINGERPRINT
key_file=~/.oci/oci_api_key.pem
tenancy=$OCI_TENANCY_OCID
region=$OCI_REGION
EOF

# Terraform
echo -e "${YELLOW}Executando Terraform...${NC}"
cd terraform
terraform init
terraform plan -out=tfplan
terraform apply tfplan

# Obter IP da instância
INSTANCE_IP=$(terraform output -raw instance_public_ip)
echo -e "${GREEN}Instância criada: $INSTANCE_IP${NC}"

# Deploy da aplicação
echo -e "${YELLOW}Fazendo deploy da aplicação...${NC}"
cd ../python

# Copiar arquivos para servidor
scp -i ~/.ssh/van_escolar_key -r ./* opc@$INSTANCE_IP:/home/opc/van-escolar/python/

# Executar deploy remoto
ssh -i ~/.ssh/van_escolar_key opc@$INSTANCE_IP << 'ENDSSH'
cd /home/opc/van-escolar/python
docker-compose -f docker-compose.producao.yml down
docker-compose -f docker-compose.producao.yml build --no-cache
docker-compose -f docker-compose.producao.yml up -d
ENDSSH

# Aguardar health check
echo -e "${YELLOW}Aguardando aplicação iniciar...${NC}"
for i in {1..30}; do
    if curl -f http://$INSTANCE_IP:8080/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Deploy realizado com sucesso!${NC}"
        echo -e "API: http://$INSTANCE_IP:8080"
        echo -e "Swagger: http://$INSTANCE_IP:8080/docs"
        exit 0
    fi
    sleep 5
done

echo -e "${RED}❌ Deploy falhou!${NC}"
exit 1
```

---

## 📊 Configuração de Ambientes

### `terraform/environments/prod/main.tf`

```hcl
terraform {
  required_version = ">= 1.6.0"
  
  required_providers {
    oci = {
      source  = "oracle/oci"
      version = "~> 5.0"
    }
  }
  
  backend "s3" {
    bucket = "van-escolar-tfstate"
    key    = "prod/terraform.tfstate"
    region = "sa-saopaulo-1"
    
    # Usar OCI Object Storage compatível com S3
    skip_credentials_validation = true
    skip_metadata_api_check     = true
    force_path_style            = true
  }
}

provider "oci" {
  tenancy_ocid     = var.tenancy_ocid
  user_ocid        = var.user_ocid
  fingerprint      = var.fingerprint
  private_key_path = "~/.oci/oci_api_key.pem"
  region           = var.region
}

# Módulo VCN
module "vcn" {
  source = "../../modules/vcn"
  
  compartment_id = var.compartment_id
  vcn_cidr       = "10.0.0.0/16"
  environment    = "prod"
}

# Módulo Autonomous Database
module "database" {
  source = "../../modules/database"
  
  compartment_id      = var.compartment_id
  db_display_name     = "van-escolar-prod"
  db_name             = "VANESCOLAR"
  is_auto_scaling_enabled = true
  is_free_tier        = true
  admin_password      = var.db_password
}

# Módulo Compute Instance
module "compute" {
  source = "../../modules/compute"
  
  compartment_id     = var.compartment_id
  availability_domain = data.oci_identity_availability_domains.ads.availability_domains[0].name
  shape              = "VM.Standard.A1.Flex"
  shape_config {
    ocpus         = 2
    memory_in_gbs = 12
  }
  
  vcn_id             = module.vcn.vcn_id
  subnet_id          = module.vcn.public_subnet_id
  
  display_name       = "van-escolar-prod"
  metadata = {
    ssh_authorized_keys = var.ssh_public_key
    user_data = base64encode(file("${path.module}/cloud-init.sh"))
  }
}

# Outputs
output "instance_public_ip" {
  value = module.compute.public_ip
}

output "database_id" {
  value = module.database.database_id
}
```

---

## 🎯 Como Usar

### 1. Configuração Inicial

```bash
# 1. Fazer fork do repositório
# 2. Configurar secrets no GitHub
# 3. Configurar OCI credentials

# 4. Testar pipeline localmente
cd terraform/scripts
chmod +x deploy.sh
./deploy.sh
```

### 2. Deploy Automático

```bash
# Fazer push para main
git checkout -b feature/nova-feature
git commit -m "feat: adicionar nova funcionalidade"
git push origin feature/nova-feature

# Criar Pull Request
# Após approval, fazer merge para main

# O pipeline será executado automaticamente:
# 1. CI Backend (testes + build Docker)
# 2. CI Mobile (testes + build APK)
# 3. CD Infra (terraform apply)
# 4. CD Deploy (deploy aplicação)
```

### 3. Monitorar Pipeline

```
GitHub → Actions → Selecionar workflow → Ver logs
```

---

## 📞 Troubleshooting

### Pipeline falha no Terraform

```bash
# Verificar secrets
echo $OCI_USER_OCID
echo $OCI_FINGERPRINT

# Testar OCI CLI
oci iam compartment list --compartment-id-in-subtree=true

# Verificar permissões
# OCI Console → Identity → Policies
```

### Deploy falha no SSH

```bash
# Verificar chave SSH
chmod 600 ~/.ssh/van_escolar_key

# Testar conexão
ssh -i ~/.ssh/van_escolar_key opc@<IP>

# Verificar security lists
# OCI Console → Networking → Security Lists
# Liberar porta 22
```

### Docker não builda

```bash
# Verificar Docker Hub credentials
# Settings → Secrets → DOCKERHUB_USERNAME, DOCKERHUB_TOKEN

# Testar build local
cd python
docker build -f Dockerfile.producao -t van-escolar-api .
```

---

**Status:** ✅ **CI/CD Completo e Automatizado**  
**Versão:** 1.0.0  
**Data:** Março 2026  
**Custo:** $0/mês (GitHub Actions Free Tier + OCI Always Free)
