# 🔐 Configuração de Secrets para CI/CD

## 📋 Secrets Necessários

Configurar no GitHub: **Settings → Secrets and variables → Actions → New repository secret**

### 1. Oracle Cloud Credentials

| Secret Name | Valor | Como Obter |
|-------------|-------|------------|
| `OCI_USER_OCID` | `ocid1.user.oc1..xxxxx` | OCI Console → Identity → Users → Copiar OCID |
| `OCI_TENANCY_OCID` | `ocid1.tenancy.oc1..xxxxx` | OCI Console → Tenancy Details → Copiar OCID |
| `OCI_FINGERPRINT` | `xx:xx:xx:xx:xx:xx:xx:xx` | `openssl rsa -pubout -outform DER -in ~/.oci/oci_api_key.pem \| openssl md5 -c` |
| `OCI_REGION` | `sa-saopaulo-1` | Região da sua instância |
| `OCI_COMPARTMENT_OCID` | `ocid1.compartment.oc1..xxxxx` | OCI Console → Identity → Compartments → Copiar OCID |
| `OCI_PRIVATE_KEY` | Conteúdo do arquivo PEM | `cat ~/.oci/oci_api_key.pem` |
| `OCI_SSH_PRIVATE_KEY` | Conteúdo da chave SSH | `cat ~/.ssh/van_escolar_oci` |
| `OCI_INSTANCE_IP` | `129.150.100.100` | IP público da instância (após deploy) |

### 2. Docker Hub

| Secret Name | Valor | Como Obter |
|-------------|-------|------------|
| `DOCKERHUB_USERNAME` | `seu-usuario` | Docker Hub username |
| `DOCKERHUB_TOKEN` | `dckr_pat_xxxx` | Docker Hub → Account Settings → Security → New Access Token |

### 3. Firebase

| Secret Name | Valor | Como Obter |
|-------------|-------|------------|
| `FIREBASE_PROJECT_ID` | `van-escolar-46ed7` | Firebase Console → Project Settings |
| `FIREBASE_SERVICE_ACCOUNT` | Conteúdo do JSON (base64) | `base64 -w 0 firebase-service-account.json` |

### 4. Variáveis de Ambiente

| Secret Name | Valor | Como Obter |
|-------------|-------|------------|
| `JWT_SECRET` | String aleatória (32+ chars) | `python -c "import secrets; print(secrets.token_urlsafe(32))"` |
| `DB_PASSWORD` | Senha forte | Gerar senha segura |
| `PRODUCTION_API_URL` | `http://129.150.100.100:8080` | IP da instância OCI |
| `ENV_PRODUCAO` | Conteúdo do .env.producao | `cat .env.producao` |

### 5. Android Keystore

| Secret Name | Valor | Como Obter |
|-------------|-------|------------|
| `ANDROID_KEYSTORE_BASE64` | Keystore em base64 | `base64 -w 0 van_escolar.keystore` |

---

## 🔧 Script de Configuração Rápida

```bash
#!/bin/bash

# Cores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}==================================${NC}"
echo -e "${GREEN}Configuração de Secrets CI/CD${NC}"
echo -e "${GREEN}==================================${NC}"

# Verificar se está no diretório raiz
if [ ! -d ".github" ]; then
    echo -e "${RED}Erro: Execute este script na raiz do repositório${NC}"
    exit 1
fi

# Gerar JWT Secret
echo -e "${YELLOW}Gerando JWT Secret...${NC}"
JWT_SECRET=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
echo "JWT_SECRET: $JWT_SECRET"
echo ""

# Gerar DB Password
echo -e "${YELLOW}Gerando DB Password...${NC}"
DB_PASSWORD=$(openssl rand -base64 24)
echo "DB_PASSWORD: $DB_PASSWORD"
echo ""

# Instruções
echo -e "${GREEN}==================================${NC}"
echo -e "${GREEN}Instruções:${NC}"
echo -e "${GREEN}==================================${NC}"
echo ""
echo "1. Acesse: https://github.com/SEU-USUARIO/van-escolar/settings/secrets/actions"
echo ""
echo "2. Adicione os seguintes secrets:"
echo ""
echo "   # Oracle Cloud"
echo "   OCI_USER_OCID=ocid1.user.oc1..xxxxx"
echo "   OCI_TENANCY_OCID=ocid1.tenancy.oc1..xxxxx"
echo "   OCI_FINGERPRINT=xx:xx:xx:xx:xx:xx:xx:xx"
echo "   OCI_REGION=sa-saopaulo-1"
echo "   OCI_COMPARTMENT_OCID=ocid1.compartment.oc1..xxxxx"
echo "   OCI_PRIVATE_KEY=<cole o conteúdo de ~/.oci/oci_api_key.pem>"
echo "   OCI_SSH_PRIVATE_KEY=<cole o conteúdo de ~/.ssh/van_escolar_oci>"
echo ""
echo "   # Docker Hub"
echo "   DOCKERHUB_USERNAME=seu-usuario"
echo "   DOCKERHUB_TOKEN=seu-token"
echo ""
echo "   # Firebase"
echo "   FIREBASE_PROJECT_ID=van-escolar-46ed7"
echo "   FIREBASE_SERVICE_ACCOUNT=$(base64 -w 0 firebase-service-account.json)"
echo ""
echo "   # Variáveis"
echo "   JWT_SECRET=$JWT_SECRET"
echo "   DB_PASSWORD=$DB_PASSWORD"
echo ""
echo "3. Após o primeiro deploy, adicione:"
echo "   OCI_INSTANCE_IP=<ip-da-sua-instancia>"
echo "   PRODUCTION_API_URL=http://<ip-da-sua-instancia>:8080"
echo ""
echo -e "${GREEN}==================================${NC}"
```

---

## 🚀 Configuração via GitHub CLI (Opcional)

```bash
# Instalar GitHub CLI
# https://cli.github.com/

# Fazer login
gh auth login

# Adicionar secrets
gh secret set OCI_USER_OCID -b"ocid1.user.oc1..xxxxx"
gh secret set OCI_TENANCY_OCID -b"ocid1.tenancy.oc1..xxxxx"
gh secret set OCI_FINGERPRINT -b"xx:xx:xx:xx:xx:xx:xx:xx"
gh secret set OCI_REGION -b"sa-saopaulo-1"
gh secret set OCI_COMPARTMENT_OCID -b"ocid1.compartment.oc1..xxxxx"

# Ler de arquivos
gh secret set OCI_PRIVATE_KEY < ~/.oci/oci_api_key.pem
gh secret set OCI_SSH_PRIVATE_KEY < ~/.ssh/van_escolar_oci
gh secret set DOCKERHUB_USERNAME < ~/.dockerhub/username
gh secret set DOCKERHUB_TOKEN < ~/.dockerhub/token

# Firebase
gh secret set FIREBASE_SERVICE_ACCOUNT < <(base64 -w 0 firebase-service-account.json)

# Variáveis
gh secret set JWT_SECRET -b"$(python -c "import secrets; print(secrets.token_urlsafe(32))")"
gh secret set DB_PASSWORD -b"$(openssl rand -base64 24)"
```

---

## ✅ Validação

Após configurar todos os secrets:

```bash
# Testar workflow
gh workflow run ci-backend.yml
gh workflow run ci-mobile.yml

# Ver status
gh run list
gh run watch
```

---

**Status:** ✅ **Secrets Configurados**  
**Próximo Passo:** Executar pipelines de CI/CD
