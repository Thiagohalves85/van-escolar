# 🚀 Guia de Deploy - Van Escolar API Python na OCI Free Tier

Este guia descreve como fazer deploy da API Python/FastAPI na Oracle Cloud Infrastructure (OCI) usando Terraform.

---

## 📋 Pré-requisitos

### 1. Conta OCI Free Tier
- Conta Oracle Cloud Free Tier ativa
- Disponível em: https://www.oracle.com/cloud/free/

### 2. Ferramentas Instaladas
```bash
# Terraform >= 1.0.0
terraform version

# OCI CLI (opcional, para gerenciamento)
oci --version

# Docker (para build local)
docker --version
```

### 3. Configurar OCI API Key
Siga o guia: https://docs.oracle.com/en-us/iaas/Content/API/Concepts/apisigningkey.htm

Resumo:
```bash
# Criar diretório
mkdir -p ~/.oci

# Gerar chave API
openssl genrsa -out ~/.oci/oci_api_key.pem 2048
chmod 600 ~/.oci/oci_api_key.pem

# Gerar fingerprint
openssl rsa -pubout -outform DER -in ~/.oci/oci_api_key.pem | openssl md5 -c
```

Adicione a chave pública no Console OCI:
- Profile → User Settings → API Keys → Add API Key

---

## 🏗️ Arquitetura do Deploy

```
┌─────────────────────────────────────────────────────────┐
│                    OCI Cloud (Free Tier)                │
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │              VCN (10.0.0.0/16)                  │   │
│  │                                                 │   │
│  │  ┌─────────────────┐      ┌─────────────────┐  │   │
│  │  │ Public Subnet   │      │ Private Subnet  │  │   │
│  │  │ (10.0.1.0/24)   │      │ (10.0.2.0/24)   │  │   │
│  │  │                 │      │                 │  │   │
│  │  │  ┌───────────┐  │      │  ┌───────────┐  │   │
│  │  │  │ Compute   │  │      │  │ Database  │  │   │
│  │  │  │ Instance  │  │      │  │ (SQLite)  │  │   │
│  │  │  │ ARM A1    │  │      │  │           │  │   │
│  │  │  │ 2 OCPUs   │  │      │  │           │  │   │
│  │  │  │ 12GB RAM  │  │      │  │           │  │   │
│  │  │  └───────────┘  │      │  └───────────┘  │   │
│  │  └─────────────────┘      └─────────────────┘  │   │
│  │                                                 │   │
│  │  ┌─────────────────────────────────────────┐   │   │
│  │  │  Internet Gateway + NAT + Service GW    │   │   │
│  │  └─────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
│  Ports: 80 (HTTP), 443 (HTTPS), 8080 (API), 22 (SSH)   │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
terraform/
├── main.tf                      # Configuração principal
├── providers.tf                 # Providers e variáveis
├── terraform.tfvars.example     # Exemplo de variáveis
├── modules/
│   ├── vcn/                     # Módulo de rede
│   │   └── main.tf
│   ├── compute/                 # Módulo de compute
│   │   └── main.tf
│   └── database/                # Módulo de banco de dados
│       └── main.tf
└── deploy_instructions.txt      # Gerado após apply
```

---

## 🚀 Passo a Passo do Deploy

### Passo 1: Preparar Variáveis

```bash
cd terraform

# Copiar exemplo
cp terraform.tfvars.example terraform.tfvars

# Editar com suas informações
nano terraform.tfvars
```

Preencha:
- `tenancy_ocid`: OCID do seu tenancy
- `user_ocid`: Seu OCID de usuário
- `fingerprint`: Fingerprint da API key
- `private_key_path`: Caminho da chave privada
- `compartment_ocid`: OCID do compartment
- `ssh_public_key`: Sua chave SSH pública

### Passo 2: Inicializar Terraform

```bash
terraform init
```

### Passo 3: Planejar Infraestrutura

```bash
terraform plan -out=tfplan
```

Revise o plano para garantir que os recursos estão corretos.

### Passo 4: Aplicar Infraestrutura

```bash
terraform apply tfplan
```

Digite `yes` quando confirmado.

### Passo 5: Aguardar Provisionamento

O provisionamento leva 5-10 minutos:
- Criação da VCN e subnets
- Criação da instância compute
- Instalação do Docker e Python
- Deploy da aplicação

### Passo 6: Verificar Deploy

```bash
# Pegar IP público
INSTANCE_IP=$(terraform output -raw instance_public_ip)

# Testar health check
curl http://$INSTANCE_IP/health

# Testar API
curl http://$INSTANCE_IP/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@email.com","senha":"test123","tipo_usuario":"RESPONSAVEL"}'

# Acessar Swagger
open http://$INSTANCE_IP/docs
```

---

## 🔧 Comandos Úteis

### Ver Outputs do Terraform
```bash
terraform output
terraform output instance_public_ip
terraform output api_url
terraform output swagger_url
```

### Conectar via SSH
```bash
ssh -i ~/.ssh/id_ed25519 opc@<INSTANCE_IP>
```

### Ver Logs da Aplicação
```bash
# SSH na instância
ssh -i ~/.ssh/id_ed25519 opc@<INSTANCE_IP>

# Ver logs do Docker
cd /opt/van-escolar
docker-compose logs -f

# Ver logs de setup
tail -f /var/log/van-escolar-setup.log
```

### Reiniciar Aplicação
```bash
ssh -i ~/.ssh/id_ed25519 opc@<INSTANCE_IP>
cd /opt/van-escolar
docker-compose restart
```

### Parar Infraestrutura
```bash
# Parar containers
ssh -i ~/.ssh/id_ed25519 opc@<INSTANCE_IP>
cd /opt/van-escolar
docker-compose down

# Destruir infraestrutura Terraform
terraform destroy
```

---

## 📊 Recursos Criados

| Recurso | Quantidade | Free Tier |
|---------|------------|-----------|
| VCN | 1 | ✅ Gratuito |
| Internet Gateway | 1 | ✅ Gratuito |
| NAT Gateway | 1 | ✅ Gratuito |
| Subnet Pública | 1 | ✅ Gratuito |
| Compute Instance (A1.Flex) | 1 | ✅ 2 OCPUs, 12GB RAM |
| Public IP | 1 | ✅ Gratuito |
| Armazenamento Boot | 50GB | ✅ Incluído |

**Custo Estimado: $0/mês (Free Tier)**

---

## 🔐 Segurança

### Security Lists Configuradas

| Porta | Protocolo | Origem | Descrição |
|-------|-----------|--------|-----------|
| 22 | TCP | 0.0.0.0/0 | SSH |
| 80 | TCP | 0.0.0.0/0 | HTTP |
| 443 | TCP | 0.0.0.0/0 | HTTPS |
| 8080 | TCP | 0.0.0.0/0 | API |

### Recomendações de Segurança

1. **Restringir SSH**:
   ```terraform
   # No módulo VCN, alterar source para seu IP
   source = "SEU_IP/32"
   ```

2. **Usar HTTPS em Produção**:
   ```terraform
   enable_https = true
   domain_name  = "api.seudominio.com"
   ```

3. **Gerar JWT Secret Forte**:
   ```bash
   openssl rand -base64 64
   ```

4. **Backup do Banco de Dados**:
   ```bash
   # Script cron para backup
   0 2 * * * scp /opt/van-escolar/data/van_escolar.db backup@server:/backups/
   ```

---

## 🐛 Troubleshooting

### Instância não responde
```bash
# Verificar status no Console OCI
# Verificar security lists
# Verificar se Docker está rodando
ssh -i ~/.ssh/id_ed25519 opc@<INSTANCE_IP>
sudo systemctl status docker
```

### Aplicação não inicia
```bash
# Ver logs
ssh -i ~/.ssh/id_ed25519 opc@<INSTANCE_IP>
cd /opt/van-escolar
docker-compose logs api

# Reiniciar
docker-compose restart
```

### Terraform falha
```bash
# Ver estado
terraform state list

# Importar recurso existente
terraform import oci_core_instance.main <instance_ocid>

# Forçar recriação
terraform apply -refresh-only
```

---

## 📈 Monitoramento

### OCI Monitoring
- Acesse: Console → Monitoring → Alarms
- Configure alarms para CPU, Memória, Disco

### Application Health
```bash
# Health check endpoint
curl http://<INSTANCE_IP>/health

# Prometheus metrics (se habilitado)
curl http://<INSTANCE_IP>/metrics
```

### Logs
```bash
# Application logs
docker-compose logs -f api

# Nginx logs
docker-compose logs -f nginx

# System logs
journalctl -u docker -f
```

---

## 🔄 CI/CD (Opcional)

### GitHub Actions Example

```yaml
# .github/workflows/deploy.yml
name: Deploy to OCI

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v2
      
      - name: Terraform Apply
        run: |
          cd terraform
          terraform init
          terraform apply -auto-approve
        env:
          TF_VAR_tenancy_ocid: ${{ secrets.OCI_TENANCY_OCID }}
          # ... outras variáveis
```

---

## 📞 Suporte

- Documentação OCI: https://docs.oracle.com/en-us/iaas/
- Terraform OCI Provider: https://registry.terraform.io/providers/oracle/oci/latest/docs
- FastAPI Docs: https://fastapi.tiangolo.com/

---

**Última atualização**: 2026-03-01  
**Versão**: 1.0.0
