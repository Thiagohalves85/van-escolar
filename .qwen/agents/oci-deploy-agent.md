# 🤖 Agente de Deploy OCI - Van Escolar Backend Python

## 📋 Visão Geral

Agente especializado em deploy automatizado da API Python/FastAPI na Oracle Cloud Infrastructure (OCI) Free Tier, seguindo as melhores práticas de DevOps em 2026.

---

## 🎯 Objetivo

Fazer deploy automático e seguro da aplicação backend Python (`/python`) na OCI Free Tier com:
- Infraestrutura como Código (Terraform)
- Containerização (Docker)
- Monitoramento e logs
- Backup automático
- SSL/TLS gratuito
- CI/CD pipeline

---

## 🏗️ Arquitetura de Deploy

```
┌─────────────────────────────────────────────────────────────────┐
│                     Oracle Cloud (Free Tier)                    │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │                    VCN (10.0.0.0/16)                      │ │
│  │                                                           │ │
│  │  ┌─────────────────────┐    ┌─────────────────────────┐  │ │
│  │  │   Public Subnet     │    │   Private Subnet        │  │ │
│  │  │   (10.0.1.0/24)     │    │   (10.0.2.0/24)         │  │ │
│  │  │                     │    │                         │  │ │
│  │  │  ┌───────────────┐  │    │  ┌───────────────────┐  │ │
│  │  │  │ Load Balancer │  │    │  │ Autonomous DB     │  │ │
│  │  │  │ (Free Tier)   │  │    │  │ (Always Free)     │  │ │
│  │  │  └──────┬────────┘  │    │  └───────────────────┘  │ │
│  │  │         │           │    │                         │  │
│  │  │  ┌──────▼────────┐  │    │                         │  │
│  │  │  │   Compute     │  │    │                         │  │
│  │  │  │   Instance    │  │    │                         │  │
│  │  │  │   ARM A1.Flex │  │    │                         │  │
│  │  │  │   2 OCPUs     │  │    │                         │  │
│  │  │  │   12GB RAM    │  │    │                         │  │
│  │  │  │   Docker      │  │    │                         │  │
│  │  │  └───────────────┘  │    │                         │  │
│  │  └─────────────────────┘    └─────────────────────────┘  │
│  └───────────────────────────────────────────────────────────┘
│                                                                 │
│  Ports: 80 (HTTP→HTTPS), 443 (HTTPS), 22 (SSH restrito)        │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Estrutura de Arquivos do Agente

```
terraform/
├── .qwen/
│   └── agents/
│       └── oci-deploy-agent.md          # Este arquivo
├── main.tf                               # Configuração principal
├── providers.tf                          # OCI Provider
├── variables.tf                          # Variáveis de entrada
├── outputs.tf                            # Outputs do deploy
├── terraform.tfvars.example              # Template de variáveis
├── modules/
│   ├── vcn/                              # Rede (VCN, Subnets, Gateways)
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   ├── compute/                          # Instância Compute ARM
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   └── cloud-init.yaml               # Bootstrap da instância
│   ├── database/                         # Banco de dados
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   ├── loadbalancer/                     # Load Balancer Free
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   └── monitoring/                       # Monitoramento e alarms
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
├── scripts/
│   ├── deploy.sh                         # Script de deploy local
│   ├── backup.sh                         # Backup do banco
│   └── ssl-setup.sh                      # Configuração SSL
└── docker/
    ├── Dockerfile                        # Dockerfile otimizado
    ├── docker-compose.yml                # Orquestração local
    └── nginx/
        ├── nginx.conf                    # Config Nginx
        └── ssl/                          # Certificados SSL
```

---

## 🚀 Passo a Passo do Deploy

### Fase 1: Preparação (Pré-requisitos)

#### 1.1. Conta OCI Free Tier
```bash
# Acesse e crie conta gratuita
https://www.oracle.com/cloud/free/

# Recursos incluídos:
# - 2 instâncias ARM A1.Flex (2 OCPUs, 12GB RAM cada)
# - 200GB armazenamento boot
# - Load Balancer gratuito (10 Mbps)
# - Autonomous Database (20GB)
# - 10TB egress/mês
```

#### 1.2. Instalar Ferramentas
```bash
# Windows (PowerShell como Admin)
winget install HashiCorp.Terraform
winget install Oracle.OCI-Cli
winget install Git.Git
winget install Docker.DockerDesktop

# Verificar instalações
terraform version
oci --version
docker --version
```

#### 1.3. Configurar OCI API Key
```bash
# PowerShell - Criar diretório
New-Item -ItemType Directory -Force -Path ~/.oci

# Gerar chave privada
openssl genrsa -out ~/.oci/oci_api_key.pem 2048
chmod 600 ~/.oci/oci_api_key.pem

# Gerar chave pública
openssl rsa -pubout -outform DER -in ~/.oci/oci_api_key.pem | openssl md5 -c
# Anotar o fingerprint gerado

# Upload no Console OCI:
# 1. Profile → User Settings
# 2. Resources → API Keys
# 3. Add API Key
# 4. Cole a chave pública de ~/.oci/oci_api_key.pem.pub
```

#### 1.4. Configurar SSH Key
```bash
# Gerar par de chaves SSH
ssh-keygen -t ed25519 -f ~/.ssh/oci_deploy -C "van-escolar-deploy"

# Anotar caminho da chave pública: ~/.ssh/oci_deploy.pub
```

---

### Fase 2: Configuração do Terraform

#### 2.1. Coletar Informações da OCI
```bash
# Login na OCI CLI
oci setup config

# Ou manualmente, pegar do Console:
# - Tenancy OCID: Profile → Tenancy → Tenancy Information
# - User OCID: Profile → User Settings → User Information
# - Compartment OCID: Governance & Administration → Compartments
# - Region: Disponível em https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm
```

#### 2.2. Configurar Arquivo de Variáveis
```bash
cd terraform
Copy-Item terraform.tfvars.example terraform.tfvars
```

Editar `terraform.tfvars`:
```hcl
# OCI Configuration
tenancy_ocid     = "ocid1.tenancy.oc1..aaaaaaa..."
user_ocid        = "ocid1.user.oc1..aaaaaaa..."
fingerprint      = "aa:bb:cc:dd:ee:ff:..."
private_key_path = "~/.oci/oci_api_key.pem"
region           = "sa-saopaulo-1"
compartment_ocid = "ocid1.compartment.oc1..aaaaaaa..."

# SSH Key (conteúdo da chave pública)
ssh_public_key = file("~/.ssh/oci_deploy.pub")

# Application Settings
app_name        = "van-escolar"
app_port        = 8080
environment     = "production"
enable_https    = true
domain_name     = "api.vanescolar.com.br"  # Opcional - para domínio próprio

# Database
db_driver       = "sqlite"  # ou "postgresql" para Autonomous DB
db_password     = "MudeEstaSenha123!@#Secure"

# JWT Security
jwt_secret      = "GerarSegredoForteAqui123!@#Secure"

# Instance Shape (Free Tier)
instance_shape  = "VM.Standard.A1.Flex"
ocpus           = 2
memory_in_gbs   = 12

# Tags
default_tags = {
  project     = "van-escolar"
  environment = "production"
  managed_by  = "terraform"
}
```

---

### Fase 3: Deploy da Infraestrutura

#### 3.1. Inicializar Terraform
```bash
cd terraform
terraform init
```

#### 3.2. Validar Configuração
```bash
terraform validate
terraform fmt -recursive
```

#### 3.3. Planejar Deploy
```bash
terraform plan -out=tfplan -var-file=terraform.tfvars
```

#### 3.4. Aplicar Infraestrutura
```bash
terraform apply tfplan
# Digite "yes" quando solicitado
```

**Tempo estimado:** 10-15 minutos

#### 3.5. Verificar Outputs
```bash
terraform output
```

---

### Fase 4: Verificação do Deploy

#### 4.1. Health Check
```bash
# Pegar IP público
$INSTANCE_IP = terraform output -raw instance_public_ip

# Testar endpoint de saúde
curl http://$INSTANCE_IP/health

# Testar API
curl http://$INSTANCE_IP/api/auth/register `
  -H "Content-Type: application/json" `
  -d '{"email":"admin@vanescolar.com","senha":"admin123","tipo_usuario":"EMPRESA"}'

# Acessar Swagger UI
Start-Process "http://$INSTANCE_IP/docs"
```

#### 4.2. Acessar Logs
```bash
# SSH na instância
ssh -i ~/.ssh/oci_deploy opc@$INSTANCE_IP

# Ver logs da aplicação
cd /opt/van-escolar
docker-compose logs -f

# Ver logs do Nginx
docker-compose logs nginx

# Ver status dos containers
docker-compose ps
```

---

## 🔐 Configuração de SSL/TLS

### Opção A: SSL Automático com Let's Encrypt (Recomendado)

O agente configura automaticamente:
```yaml
# cloud-init.yaml (módulo compute)
packages:
  - certbot
  - python3-certbot-nginx

runcmd:
  - certbot --nginx -d api.vanescolar.com.br --non-interactive --agree-tos --email admin@vanescolar.com
```

### Opção B: SSL Manual
```bash
# Gerar certificado auto-assinado (desenvolvimento)
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/ssl/private/van-escolar.key \
  -out /etc/ssl/certs/van-escolar.crt
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions (.github/workflows/deploy.yml)
```yaml
name: Deploy Van Escolar API

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

env:
  TF_VERSION: 1.6.0
  OCI_REGION: sa-saopaulo-1

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          cd python
          pip install -r requirements.txt
          pip install pytest pytest-cov
      
      - name: Run tests
        run: |
          cd python
          pytest tests/ -v --cov=app --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Build Docker image
        run: |
          cd python
          docker build -t van-escolar-api:${{ github.sha }} .
      
      - name: Push to OCI Registry
        run: |
          # Configurar OCI Container Registry
          echo "${{ secrets.OCI_AUTH_TOKEN }}" | docker login -u "${{ secrets.OCI_USERNAME }}" --password-stdin region-key.oraclecloud.com
          docker tag van-escolar-api:${{ github.sha }} region-key.oraclecloud.com/namespace/van-escolar-api:${{ github.sha }}
          docker push region-key.oraclecloud.com/namespace/van-escolar-api:${{ github.sha }}

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment: production
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: ${{ env.TF_VERSION }}
      
      - name: Terraform Init
        run: terraform init
        working-directory: terraform
      
      - name: Terraform Apply
        run: terraform apply -auto-approve
        working-directory: terraform
        env:
          TF_VAR_tenancy_ocid: ${{ secrets.OCI_TENANCY_OCID }}
          TF_VAR_user_ocid: ${{ secrets.OCI_USER_OCID }}
          TF_VAR_fingerprint: ${{ secrets.OCI_FINGERPRINT }}
          TF_VAR_private_key_path: /tmp/oci_key.pem
          TF_VAR_compartment_ocid: ${{ secrets.OCI_COMPARTMENT_OCID }}
          TF_VAR_ssh_public_key: ${{ secrets.SSH_PUBLIC_KEY }}
      
      - name: Deploy Application
        run: |
          ssh -i /tmp/deploy_key -o StrictHostKeyChecking=no opc@${{ terraform.output.instance_public_ip }} '
            cd /opt/van-escolar &&
            docker-compose pull &&
            docker-compose up -d
          '
```

---

## 📊 Monitoramento

### OCI Monitoring & Alarms
```hcl
# modules/monitoring/main.tf
resource "oci_monitoring_alarm" "cpu_high" {
  compartment_id = var.compartment_ocid
  display_name   = "CPU Utilization High"
  metric_name    = "CpuUtilization"
  namespace      = "oci_computeagent"
  statistic      = "MEAN"
  threshold      = 80
  period         = "PT5M"
  severity       = "WARNING"
  
  destinations = [
    oci_notifications_notification_topic.monitoring.id
  ]
}

resource "oci_monitoring_alarm" "memory_high" {
  compartment_id = var.compartment_ocid
  display_name   = "Memory Utilization High"
  metric_name    = "MemoryUtilization"
  namespace      = "oci_computeagent"
  statistic      = "MEAN"
  threshold      = 85
  period         = "PT5M"
  severity       = "WARNING"
}
```

### Dashboard de Métricas
```bash
# Acessar Console OCI → Monitoring → Metrics
# Métricas disponíveis:
# - CPU Utilization
# - Memory Utilization
# - Disk Read/Write
# - Network In/Out
```

---

## 💾 Backup Automático

### Script de Backup (scripts/backup.sh)
```bash
#!/bin/bash
# Backup automático do SQLite

BACKUP_DIR="/backups/van-escolar"
DATE=$(date +%Y%m%d_%H%M%S)
DB_PATH="/opt/van-escolar/data/van_escolar.db"

mkdir -p $BACKUP_DIR

# Criar backup
cp $DB_PATH $BACKUP_DIR/van_escolar_$DATE.db

# Comprimir
gzip $BACKUP_DIR/van_escolar_$DATE.db

# Manter apenas últimos 7 backups
find $BACKUP_DIR -name "*.db.gz" -mtime +7 -delete

# Upload para OCI Object Storage (opcional)
oci os object put \
  --bucket-name van-escolar-backups \
  --file $BACKUP_DIR/van_escolar_$DATE.db.gz \
  --name backups/van_escolar_$DATE.db.gz

echo "Backup completed: van_escolar_$DATE.db.gz"
```

### Cron Job (configurado via cloud-init)
```bash
# /etc/cron.d/van-escolar-backup
0 2 * * * root /opt/van-escolar/scripts/backup.sh >> /var/log/van-escolar-backup.log 2>&1
```

---

## 🔧 Troubleshooting

### Problema: Instância não responde
```bash
# 1. Verificar Security Lists no Console OCI
#    - Porta 8080 deve estar liberada

# 2. Verificar status da instância
ssh -i ~/.ssh/oci_deploy opc@$INSTANCE_IP

# 3. Verificar Docker
sudo systemctl status docker
sudo systemctl restart docker

# 4. Verificar containers
docker-compose ps
docker-compose logs api
```

### Problema: Terraform falha
```bash
# Verificar estado
terraform state list

# Forçar refresh
terraform apply -refresh-only

# Importar recurso existente
terraform import oci_core_instance.main <instance_ocid>

# Destruir e recriar (último recurso)
terraform destroy
terraform apply
```

### Problema: Aplicação não inicia
```bash
# SSH na instância
ssh -i ~/.ssh/oci_deploy opc@$INSTANCE_IP

# Ver logs detalhados
cd /opt/van-escolar
docker-compose logs -f api

# Verificar variáveis de ambiente
docker-compose exec api env

# Reiniciar aplicação
docker-compose restart api
```

---

## 📈 Otimizações de Custo

### Recursos Free Tier Utilizados
| Recurso | Quantidade | Valor |
|---------|------------|-------|
| Compute A1.Flex | 2 OCPUs, 12GB RAM | $0/mês |
| Boot Volume | 50GB | $0/mês |
| Load Balancer | 10 Mbps | $0/mês |
| Object Storage | 10GB | $0/mês |
| Egress | 10TB/mês | $0/mês |

### Custo Estimado
**Total: $0/mês** (dentro do Free Tier)

---

## 🎯 Próximos Passos

Após o deploy:
1. ✅ Backend Python rodando na OCI
2. ⏭️ Executar agente de build do APK Flutter
3. ⏭️ Executar agente de configuração do Firebase

---

## 📞 Suporte

- **Documentação OCI:** https://docs.oracle.com/en-us/iaas/
- **Terraform Provider:** https://registry.terraform.io/providers/oracle/oci/latest/docs
- **FastAPI:** https://fastapi.tiangolo.com/
- **Docker:** https://docs.docker.com/

---

**Versão do Agente:** 1.0.0  
**Última Atualização:** 2026-03-02  
**Compatibilidade:** OCI Free Tier, Python 3.11, FastAPI, Docker, Terraform 1.6+
