# 🚀 Van Escolar - Deploy com Terraform na OCI Free Tier

## 📋 Visão Geral

Este diretório contém toda a configuração Terraform para deploy automático da API Python/FastAPI na Oracle Cloud Infrastructure (OCI) Free Tier.

## 🏗️ Arquitetura

```
┌─────────────────────────────────────────────────────────────┐
│                    OCI Free Tier                            │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  VCN: 10.0.0.0/16                                     │ │
│  │                                                       │ │
│  │  ┌──────────────┐      ┌──────────────┐              │ │
│  │  │ Public       │      │ Private      │              │ │
│  │  │ Subnet       │      │ Subnet       │              │ │
│  │  │ 10.0.1.0/24  │      │ 10.0.2.0/24  │              │ │
│  │  │              │      │              │              │ │
│  │  │ ┌──────────┐ │      │ ┌──────────┐ │              │ │
│  │  │ │ Compute  │ │      │ │ Database │ │              │ │
│  │  │ │ Instance │ │      │ │ (SQLite) │ │              │ │
│  │  │ │ ARM A1   │ │      │ │          │ │              │ │
│  │  │ │ 2 OCPUs  │ │      │ │          │ │              │ │
│  │  │ │ 12GB RAM │ │      │ │          │ │              │ │
│  │  │ └──────────┘ │      │ └──────────┘ │              │ │
│  │  └──────────────┘      └──────────────┘              │ │
│  └───────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Estrutura de Arquivos

```
terraform/
├── main.tf                      # Configuração principal
├── providers.tf                 # Providers e variáveis globais
├── terraform.tfvars.example     # Exemplo de variáveis
├── terraform.tfvars             # Variáveis (criar a partir do exemplo)
├── setup.sh                     # Script de setup inicial
├── DEPLOY.md                    # Guia completo de deploy
├── modules/
│   ├── vcn/                     # Módulo de rede (VCN, subnets, gateways)
│   │   └── main.tf
│   ├── compute/                 # Módulo de compute instance
│   │   └── main.tf
│   └── database/                # Módulo de banco de dados
│       └── main.tf
└── deploy_instructions.txt      # Gerado após apply
```

## 🚀 Quick Start

### 1. Rodar Setup Inicial

```bash
cd terraform
chmod +x setup.sh
./setup.sh
```

O script vai:
- Gerar chave SSH
- Gerar OCI API Key
- Coletar informações OCI
- Criar `terraform.tfvars`

### 2. Configurar OCI API Key

Adicione a chave pública gerada no Console OCI:
- Acesse: https://cloud.oracle.com/
- Profile → User Settings → API Keys → Add API Key
- Upload do arquivo `~/.oci/oci_api_key.pem`

### 3. Deploy com Terraform

```bash
terraform init
terraform plan -out=tfplan
terraform apply tfplan
```

### 4. Testar API

```bash
# Pegar IP público
INSTANCE_IP=$(terraform output -raw instance_public_ip)

# Testar
curl http://$INSTANCE_IP/health
curl http://$INSTANCE_IP/docs
```

## 📊 Recursos Criados

| Recurso | Especificação | Free Tier |
|---------|--------------|-----------|
| **VCN** | 10.0.0.0/16 | ✅ |
| **Internet Gateway** | 1 | ✅ |
| **NAT Gateway** | 1 | ✅ |
| **Public Subnet** | 10.0.1.0/24 | ✅ |
| **Private Subnet** | 10.0.2.0/24 | ✅ |
| **Compute Instance** | VM.Standard.A1.Flex | ✅ |
| **OCPUs** | 2 (ARM Ampere) | ✅ |
| **Memory** | 12 GB | ✅ |
| **Boot Volume** | 50 GB | ✅ |
| **Public IP** | 1 | ✅ |

**Custo: $0/mês** (dentro do Free Tier)

## 🔧 Comandos Úteis

### Ver Outputs
```bash
terraform output
terraform output instance_public_ip
terraform output api_url
terraform output swagger_url
```

### Conectar SSH
```bash
ssh -i ~/.ssh/van_escolar_oci opc@$(terraform output -raw instance_public_ip)
```

### Ver Logs
```bash
# SSH na instância
ssh -i ~/.ssh/van_escolar_oci opc@<IP>

# Logs Docker
cd /opt/van-escolar
docker-compose logs -f
```

### Destruir Infraestrutura
```bash
terraform destroy
```

## 🔐 Segurança

### Portas Abertas

| Porta | Protocolo | Descrição |
|-------|-----------|-----------|
| 22 | TCP | SSH |
| 80 | TCP | HTTP (Nginx) |
| 443 | TCP | HTTPS (Nginx) |
| 8080 | TCP | API direta |

### Recomendações

1. **Restringir SSH** para seu IP no `terraform/modules/vcn/main.tf`
2. **Gerar JWT Secret forte** no `terraform.tfvars`
3. **Habilitar HTTPS** para produção
4. **Backup regular** do banco de dados SQLite

## 📝 Variáveis Principais

| Variável | Descrição | Default |
|----------|-----------|---------|
| `region` | Região OCI | `sa-saopaulo-1` |
| `instance_shape` | Shape da instância | `VM.Standard.A1.Flex` |
| `ocpus` | Número de OCPUs | `2` |
| `memory_in_gbs` | Memória em GB | `12` |
| `app_port` | Porta da API | `8080` |
| `db_driver` | Driver do banco | `sqlite` |
| `jwt_secret` | Secret para JWT | (gerar) |

## 🐛 Troubleshooting

### Instância não responde
- Verificar Security Lists no Console OCI
- Verificar se Docker está rodando: `sudo systemctl status docker`
- Verificar logs: `docker-compose ps`

### Terraform falha
- Verificar credenciais OCI
- Verificar quotas da conta Free Tier
- Usar `terraform apply -refresh-only`

### Aplicação não inicia
- Verificar logs: `docker-compose logs api`
- Verificar porta: `netstat -tlnp | grep 8000`
- Reiniciar: `docker-compose restart`

## 📚 Documentação Adicional

- [DEPLOY.md](./DEPLOY.md) - Guia completo de deploy
- [OCI Documentation](https://docs.oracle.com/en-us/iaas/)
- [Terraform OCI Provider](https://registry.terraform.io/providers/oracle/oci/latest/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

## 💰 Custos

Todos os recursos utilizados estão dentro do **Oracle Cloud Free Tier**:

- **Compute ARM Ampere**: Até 4 OCPUs e 24GB RAM gratuitos
- **VCN e Gateways**: Gratuitos
- **Public IP**: Gratuito para instâncias Always Free
- **Armazenamento**: 200GB gratuitos total

**Custo estimado: $0/mês**

---

**Versão**: 1.0.0  
**Última atualização**: 2026-03-01
