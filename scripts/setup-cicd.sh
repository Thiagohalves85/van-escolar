#!/bin/bash
set -e

# =============================================================================
# Van Escolar - Setup Automático de CI/CD
# =============================================================================
# Este script configura automaticamente:
# 1. Secrets no GitHub
# 2. OCI Credentials
# 3. Docker Hub
# 4. Firebase
# 5. Variáveis de ambiente
# =============================================================================

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Funções de log
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Verificar dependências
check_dependencies() {
    log_info "Verificando dependências..."
    
    if ! command -v gh &> /dev/null; then
        log_error "GitHub CLI não instalado. Instale em: https://cli.github.com/"
        exit 1
    fi
    
    if ! command -v python3 &> /dev/null; then
        log_error "Python3 não instalado"
        exit 1
    fi
    
    if ! command -v openssl &> /dev/null; then
        log_error "OpenSSL não instalado"
        exit 1
    fi
    
    log_success "Todas as dependências verificadas"
}

# Verificar autenticação GitHub
check_github_auth() {
    log_info "Verificando autenticação GitHub..."
    
    if ! gh auth status &> /dev/null; then
        log_warning "GitHub CLI não autenticado"
        log_info "Autenticando..."
        gh auth login
    fi
    
    log_success "GitHub CLI autenticado"
}

# Gerar secrets aleatórios
generate_secrets() {
    log_info "Gerando secrets aleatórios..."
    
    # JWT Secret
    JWT_SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
    log_success "JWT Secret gerado"
    
    # DB Password
    DB_PASSWORD=$(openssl rand -base64 24 | tr -d '\n')
    log_success "DB Password gerado"
    
    echo ""
}

# Configurar OCI
setup_oci() {
    log_info "Configurando Oracle Cloud Infrastructure..."
    
    echo ""
    echo "=== Oracle Cloud Credentials ==="
    echo ""
    
    # Obter OCI User OCID
    read -p "OCI User OCID: " OCI_USER_OCID
    read -p "OCI Tenancy OCID: " OCI_TENANCY_OCID
    read -p "OCI Fingerprint: " OCI_FINGERPRINT
    read -p "OCI Region (sa-saopaulo-1): " OCI_REGION
    OCI_REGION=${OCI_REGION:-sa-saopaulo-1}
    read -p "OCI Compartment OCID: " OCI_COMPARTMENT_OCID
    
    # Ler chave privada OCI
    echo ""
    log_info "Chave privada OCI (~/.oci/oci_api_key.pem):"
    if [ -f ~/.oci/oci_api_key.pem ]; then
        OCI_PRIVATE_KEY=$(cat ~/.oci/oci_api_key.pem)
        log_success "Chave OCI carregada"
    else
        log_warning "Chave OCI não encontrada. Gerando nova chave..."
        mkdir -p ~/.oci
        openssl genrsa -out ~/.oci/oci_api_key.pem 2048
        chmod 600 ~/.oci/oci_api_key.pem
        OCI_PRIVATE_KEY=$(cat ~/.oci/oci_api_key.pem)
        
        # Gerar fingerprint
        OCI_FINGERPRINT=$(openssl rsa -pubout -outform DER -in ~/.oci/oci_api_key.pem 2>/dev/null | openssl md5 -c | awk '{print $2}')
        log_success "Nova chave OCI gerada. Fingerprint: $OCI_FINGERPRINT"
        log_warning "Adicione a chave pública no OCI Console!"
        echo "Conteúdo da chave pública:"
        cat ~/.oci/oci_api_key.pem.pub
        echo ""
    fi
    
    # Chave SSH
    echo ""
    log_info "Chave SSH (~/.ssh/van_escolar_oci):"
    if [ -f ~/.ssh/van_escolar_oci ]; then
        OCI_SSH_KEY=$(cat ~/.ssh/van_escolar_oci)
        log_success "Chave SSH carregada"
    else
        log_warning "Chave SSH não encontrada. Gerando..."
        ssh-keygen -t rsa -b 4096 -f ~/.ssh/van_escolar_oci -N ""
        OCI_SSH_KEY=$(cat ~/.ssh/van_escolar_oci)
        log_success "Nova chave SSH gerada"
        echo "Chave pública (adicionar no OCI):"
        cat ~/.ssh/van_escolar_oci.pub
        echo ""
    fi
    
    # Adicionar secrets no GitHub
    log_info "Adicionando secrets no GitHub..."
    
    gh secret set OCI_USER_OCID -b"$OCI_USER_OCID"
    gh secret set OCI_TENANCY_OCID -b"$OCI_TENANCY_OCID"
    gh secret set OCI_FINGERPRINT -b"$OCI_FINGERPRINT"
    gh secret set OCI_REGION -b"$OCI_REGION"
    gh secret set OCI_COMPARTMENT_OCID -b"$OCI_COMPARTMENT_OCID"
    gh secret set OCI_PRIVATE_KEY -b"$OCI_PRIVATE_KEY"
    gh secret set OCI_SSH_PRIVATE_KEY -b"$OCI_SSH_KEY"
    
    log_success "Secrets OCI configurados"
}

# Configurar Docker Hub
setup_dockerhub() {
    log_info "Configurando Docker Hub..."
    
    echo ""
    echo "=== Docker Hub Credentials ==="
    echo ""
    
    read -p "Docker Hub Username: " DOCKERHUB_USERNAME
    read -sp "Docker Hub Token: " DOCKERHUB_TOKEN
    echo ""
    
    gh secret set DOCKERHUB_USERNAME -b"$DOCKERHUB_USERNAME"
    gh secret set DOCKERHUB_TOKEN -b"$DOCKERHUB_TOKEN"
    
    log_success "Docker Hub configurado"
}

# Configurar Firebase
setup_firebase() {
    log_info "Configurando Firebase..."
    
    echo ""
    echo "=== Firebase Configuration ==="
    echo ""
    
    read -p "Firebase Project ID: " FIREBASE_PROJECT_ID
    FIREBASE_PROJECT_ID=${FIREBASE_PROJECT_ID:-van-escolar-46ed7}
    
    if [ -f python/firebase-service-account.json ]; then
        FIREBASE_SA=$(base64 -w 0 python/firebase-service-account.json)
        log_success "Firebase Service Account carregado"
    else
        log_warning "firebase-service-account.json não encontrado"
        log_info "Pule esta etapa e adicione manualmente depois"
        FIREBASE_SA=""
    fi
    
    gh secret set FIREBASE_PROJECT_ID -b"$FIREBASE_PROJECT_ID"
    
    if [ -n "$FIREBASE_SA" ]; then
        gh secret set FIREBASE_SERVICE_ACCOUNT -b"$FIREBASE_SA"
    fi
    
    log_success "Firebase configurado"
}

# Configurar variáveis
setup_variables() {
    log_info "Configurando variáveis de ambiente..."
    
    echo ""
    echo "=== Environment Variables ==="
    echo ""
    
    # JWT Secret
    JWT_SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
    gh secret set JWT_SECRET -b"$JWT_SECRET"
    log_success "JWT Secret configurado"
    
    # DB Password
    DB_PASSWORD=$(openssl rand -base64 24 | tr -d '\n')
    gh secret set DB_PASSWORD -b"$DB_PASSWORD"
    log_success "DB Password configurado"
    
    # Production API URL (será atualizado após deploy)
    gh secret set PRODUCTION_API_URL -b"http://placeholder:8080"
    log_warning "PRODUCTION_API_URL configurado como placeholder. Atualize após o deploy"
    
    # Android Keystore
    if [ -f mobile/van_escolar/android/van_escolar.keystore ]; then
        KEYSTORE_B64=$(base64 -w 0 mobile/van_escolar/android/van_escolar.keystore)
        gh secret set ANDROID_KEYSTORE_BASE64 -b"$KEYSTORE_B64"
        log_success "Android Keystore configurado"
    else
        log_warning "Android Keystore não encontrado. Build de APK falhará até configurar"
    fi
}

# Criar environments
create_environments() {
    log_info "Criando environments..."
    
    # Nota: GitHub CLI não suporta criação de environments via API ainda
    # Usuário deve criar manualmente
    log_warning "Crie os environments manualmente:"
    echo "  1. Acesse: https://github.com/SEU-USUARIO/van-escolar/settings/environments"
    echo "  2. Clique em 'New environment'"
    echo "  3. Crie: production"
    echo ""
}

# Main
main() {
    echo ""
    echo -e "${GREEN}============================================${NC}"
    echo -e "${GREEN}Van Escolar - CI/CD Setup Automático${NC}"
    echo -e "${GREEN}============================================${NC}"
    echo ""
    
    check_dependencies
    check_github_auth
    generate_secrets
    setup_oci
    setup_dockerhub
    setup_firebase
    setup_variables
    create_environments
    
    echo ""
    echo -e "${GREEN}============================================${NC}"
    echo -e "${GREEN}Setup Concluído!${NC}"
    echo -e "${GREEN}============================================${NC}"
    echo ""
    echo "⚠️  IMPORTANTE: Repositório PRIVADO"
    echo ""
    echo "1. Verifique os secrets em:"
    echo "   https://github.com/SEU-USUARIO/van-escolar/settings/secrets/actions"
    echo ""
    echo "2. Crie os environments:"
    echo "   https://github.com/SEU-USUARIO/van-escolar/settings/environments"
    echo "   - production"
    echo ""
    echo "3. Execute o primeiro deploy:"
    echo "   git push origin main"
    echo ""
    echo "4. Monitore o pipeline:"
    echo "   https://github.com/SEU-USUARIO/van-escolar/actions"
    echo ""
    echo "🔒 Seu repositório é PRIVADO e seguro!"
    echo "   Apenas você e colaboradores autorizados têm acesso."
    echo ""
    echo -e "${GREEN}============================================${NC}"
}

# Executar
main
