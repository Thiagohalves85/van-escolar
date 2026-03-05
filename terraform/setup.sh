#!/bin/bash

# =============================================================================
# Van Escolar - Script de Setup Inicial para OCI
# =============================================================================
# Este script ajuda a configurar as chaves e variáveis necessárias
# =============================================================================

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║     🚐 Van Escolar - OCI Setup Script                 ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════╝${NC}"
echo ""

# Check if running on Windows (Git Bash)
if [[ "$OSTYPE" == "msys" ]]; then
    IS_WINDOWS=true
    echo -e "${YELLOW}Detectado Windows (Git Bash)${NC}"
else
    IS_WINDOWS=false
fi

# =============================================================================
# 1. Generate SSH Key
# =============================================================================
echo -e "${BLUE}[1/4] Gerando chave SSH...${NC}"
SSH_KEY_DIR="$HOME/.ssh"
SSH_KEY_NAME="van_escolar_oci"

if [ ! -f "$SSH_KEY_DIR/$SSH_KEY_NAME" ]; then
    ssh-keygen -t ed25519 -f "$SSH_KEY_DIR/$SSH_KEY_NAME" -C "van-escolar-oci" -N ""
    echo -e "${GREEN}✓ Chave SSH gerada: $SSH_KEY_DIR/$SSH_KEY_NAME${NC}"
else
    echo -e "${YELLOW}! Chave SSH já existe: $SSH_KEY_DIR/$SSH_KEY_NAME${NC}"
fi

# =============================================================================
# 2. Generate OCI API Key
# =============================================================================
echo -e "${BLUE}[2/4] Gerando OCI API Key...${NC}"
OCI_KEY_DIR="$HOME/.oci"
OCI_KEY_NAME="oci_api_key"

mkdir -p "$OCI_KEY_DIR"

if [ ! -f "$OCI_KEY_DIR/$OCI_KEY_NAME.pem" ]; then
    openssl genrsa -out "$OCI_KEY_DIR/$OCI_KEY_NAME.pem" 2048
    chmod 600 "$OCI_KEY_DIR/$OCI_KEY_NAME.pem"
    echo -e "${GREEN}✓ OCI API Key gerada: $OCI_KEY_DIR/$OCI_KEY_NAME.pem${NC}"
else
    echo -e "${YELLOW}! OCI API Key já existe: $OCI_KEY_DIR/$OCI_KEY_NAME.pem${NC}"
fi

# Generate fingerprint
echo -e "${BLUE}Generating fingerprint...${NC}"
if [[ "$IS_WINDOWS" == true ]]; then
    FINGERPRINT=$(openssl rsa -pubout -outform DER -in "$OCI_KEY_DIR/$OCI_KEY_NAME.pem" 2>/dev/null | openssl md5 -c | sed 's/^.* //')
else
    FINGERPRINT=$(openssl rsa -pubout -outform DER -in "$OCI_KEY_DIR/$OCI_KEY_NAME.pem" 2>/dev/null | openssl md5 -c | awk '{print $NF}')
fi

echo -e "${GREEN}✓ Fingerprint: $FINGERPRINT${NC}"
echo ""
echo -e "${YELLOW}IMPORTANTE: Adicione a chave pública no Console OCI:${NC}"
echo "1. Acesse: https://cloud.oracle.com/"
echo "2. Profile → User Settings → API Keys"
echo "3. Clique em 'Add API Key'"
echo "4. Selecione 'Upload public key file'"
echo "5. Selecione: $OCI_KEY_DIR/$OCI_KEY_NAME.pem"
echo ""

# =============================================================================
# 3. Get OCI Information
# =============================================================================
echo -e "${BLUE}[3/4] Coletando informações OCI...${NC}"
echo ""
echo -e "${YELLOW}Você precisará das seguintes informações do Console OCI:${NC}"
echo ""

read -p "Tenancy OCID: " TENANCY_OCID
read -p "User OCID: " USER_OCID
read -p "Compartment OCID: " COMPARTMENT_OCID
read -p "Region (default: sa-saopaulo-1): " REGION
REGION=${REGION:-sa-saopaulo-1}

# =============================================================================
# 4. Create terraform.tfvars
# =============================================================================
echo -e "${BLUE}[4/4] Criando arquivo terraform.tfvars...${NC}"

# Read SSH public key
SSH_PUBLIC_KEY=$(cat "$SSH_KEY_DIR/$SSH_KEY_NAME.pub")

# Create terraform.tfvars
cat > terraform/terraform.tfvars << EOF
# =============================================================================
# Van Escolar - Terraform Variables
# =============================================================================
# Gerado automaticamente em: $(date)
# =============================================================================

# OCI Authentication
tenancy_ocid     = "$TENANCY_OCID"
user_ocid        = "$USER_OCID"
fingerprint      = "$FINGERPRINT"
private_key_path = "$OCI_KEY_DIR/$OCI_KEY_NAME.pem"

# OCI Region and Compartment
region           = "$REGION"
compartment_ocid = "$COMPARTMENT_OCID"

# SSH Key
ssh_public_key = "$SSH_PUBLIC_KEY"
ssh_private_key_path = "$SSH_KEY_DIR/$SSH_KEY_NAME"

# Instance Configuration (Free Tier)
instance_shape = "VM.Standard.A1.Flex"
ocpus          = 2
memory_in_gbs  = 12

# Application Configuration
app_name        = "van-escolar"
app_environment = "prod"
app_port        = 8080

# JWT Secret - IMPORTANTE: Gere um valor único com: openssl rand -base64 64
# NUNCA compartilhe este valor ou o coloque no version control
jwt_secret = "CHANGE_THIS_JWT_SECRET_RUN_openssl_rand_-base64_64"

# Database
db_driver = "sqlite"

# Optional
enable_https = false
domain_name  = ""

# Tags
default_tags = {
  Application = "van-escolar"
  ManagedBy   = "terraform"
  Environment = "prod"
}
EOF

echo -e "${GREEN}✓ terraform.tfvars criado em terraform/terraform.tfvars${NC}"

# =============================================================================
# Summary
# =============================================================================
echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║              ✅ Setup Completed!                      ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${BLUE}Próximos passos:${NC}"
echo ""
echo "1. Adicione a chave API no Console OCI (instruções acima)"
echo ""
echo "2. Gere um JWT Secret único:"
echo "   openssl rand -base64 64"
echo ""
echo "3. Atualize o terraform/terraform.tfvars com o JWT Secret gerado"
echo "   EDITE O ARQUIVO E SUBSTITUA O VALOR DE jwt_secret"
echo ""
echo "4. Inicialize o Terraform:"
echo "   cd terraform"
echo "   terraform init"
echo ""
echo "5. Planeje a infraestrutura:"
echo "   terraform plan -out=tfplan"
echo ""
echo "6. Aplique o deploy:"
echo "   terraform apply tfplan"
echo ""
echo -e "${YELLOW}Tempo estimado de deploy: 5-10 minutos${NC}"
echo ""
echo -e "${RED}⚠️  ATENÇÃO: NUNCA faça commit do arquivo terraform.tfvars!${NC}"
echo ""
