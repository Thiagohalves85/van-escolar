# 🚀 CI/CD - Deploy Backend + APK Automático

## 📋 Visão Geral

Pipeline CI/CD totalmente integrado que:
1. ✅ Faz deploy do **backend na Oracle OCI**
2. ✅ Gera **APK do Flutter** automaticamente
3. ✅ Cria **Release no GitHub** com APK e informações
4. ✅ Configura APK com **IP da instância OCI** automaticamente

---

## 🔄 Fluxo do Pipeline

```
┌─────────────────┐
│  git push main  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  CI Backend     │
│  (Test + Build) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  CI Mobile      │
│  (Test + Build) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  CD Infra       │
│  (Terraform)    │
└────────┬────────┘
         │
         ├──────────────────┐
         │                  │
         ▼                  ▼
┌─────────────────┐ ┌─────────────┐
│  Deploy Backend │ │  Build APK  │
│  (OCI)          │ │  (Release)  │
└────────┬────────┘ └──────┬──────┘
         │                  │
         └──────────┬───────┘
                    │
                    ▼
         ┌───────────────────┐
         │  GitHub Release   │
         │  + Notificação    │
         └───────────────────┘
```

---

## 🎯 Como Funciona

### 1. Push para Main

```bash
git commit -m "feat: nova funcionalidade"
git push origin main
```

### 2. Pipeline Automático

O GitHub Actions executa:

**Stage 1: CI Backend**
- ✅ Lint (flake8, black, mypy)
- ✅ Testes (pytest)
- ✅ Build Docker Image
- ✅ Push para Docker Hub

**Stage 2: CI Mobile**
- ✅ Analyze (flutter analyze)
- ✅ Testes (flutter test)
- ✅ Build APK (se configurado)

**Stage 3: CD Infra**
- ✅ Terraform Plan
- ✅ Terraform Apply
- ✅ Cria infraestrutura na OCI

**Stage 4: CD Deploy + APK**
- ✅ Deploy backend na OCI
- ✅ Build APK com IP da OCI
- ✅ Cria Release no GitHub
- ✅ Notificações

### 3. Resultado Final

**Backend:**
- 🌐 API: http://<IP-OCI>:8080
- 📖 Swagger: http://<IP-OCI>:8080/docs

**Mobile:**
- 📱 APK: GitHub Releases
- ⬇️ Download: app-release.apk

---

## 📄 Workflow Principal

**Arquivo:** `.github/workflows/cd-deploy.yml`

### Jobs

| Job | Função | Duração |
|-----|--------|---------|
| `deploy-backend` | Deploy na OCI | ~5 min |
| `build-apk` | Build do APK | ~10 min |
| `notify-complete` | Notificação final | ~30 sec |

### Features

#### 1. Deploy Backend Automático

```yaml
- SSH na instância OCI
- Pull do código
- Copy do .env.producao
- Copy do firebase-service-account.json
- Docker Compose down
- Docker Compose build + up
- Health check automático
- Migrations automáticas
```

#### 2. Build APK Automático

```yaml
- Set up Flutter
- Set up Java
- Decode do keystore
- Build APK com IP da OCI
- Upload do APK
- Create GitHub Release
```

#### 3. Release Automático

```yaml
Tag: v1.0.<run_number>
Nome: Release v1.0.<run_number> - Deploy Automático
Arquivo: app-release.apk
Body:
  - Status do backend
  - URL da API
  - URL do Swagger
  - Download do APK
  - Commit message
```

---

## 🎮 Uso Manual (Workflow Dispatch)

### Acionar Deploy Manualmente

1. Acesse: https://github.com/SEU-USUARIO/van-escolar/actions/workflows/cd-deploy.yml
2. Clique em **"Run workflow"**
3. Selecione:
   - **Environment:** production
   - **Build APK:** true/false
4. Clique em **"Run workflow"**

### Inputs

| Input | Tipo | Default | Descrição |
|-------|------|---------|-----------|
| `environment` | choice | production | production ou staging |
| `build_apk` | boolean | true | Build APK junto com deploy |

---

## 📊 Exemplo de Release no GitHub

```
## 🚀 Deploy Automático

### Backend
- ✅ Deploy realizado na OCI
- 🌐 API: http://129.150.100.100:8080
- 📖 Swagger: http://129.150.100.100:8080/docs

### Mobile
- ✅ APK gerada automaticamente
- 📱 Download: app-release.apk

### Mudanças
feat: adicionar nova funcionalidade (abc1234)
```

---

## 🔧 Configuração de Secrets

### Secrets Obrigatórios

```bash
# Oracle Cloud
OCI_USER_OCID=ocid1.user.oc1..xxxxx
OCI_TENANCY_OCID=ocid1.tenancy.oc1..xxxxx
OCI_FINGERPRINT=xx:xx:xx:xx:xx:xx:xx:xx
OCI_REGION=sa-saopaulo-1
OCI_COMPARTMENT_OCID=ocid1.compartment.oc1..xxxxx
OCI_PRIVATE_KEY=<conteúdo PEM>
OCI_SSH_PRIVATE_KEY=<conteúdo PEM>
OCI_INSTANCE_IP=<ip-da-instancia>

# Docker Hub
DOCKERHUB_USERNAME=seu-usuario
DOCKERHUB_TOKEN=seu-token

# Firebase
FIREBASE_PROJECT_ID=van-escolar-46ed7
FIREBASE_SERVICE_ACCOUNT=<base64 do JSON>

# Variáveis
JWT_SECRET=<chave-secreta-forte>
DB_PASSWORD=<senha-forte>
PRODUCTION_API_URL=http://<IP-OCI>:8080
ENV_PRODUCAO=<conteúdo do .env.producao>

# Android
ANDROID_KEYSTORE_BASE64=<base64 do keystore>
```

---

## 🧪 Testando o Pipeline

### 1. Testar Backend

```bash
# Fazer commit
git add python/
git commit -m "test: backend changes"
git push origin main

# Monitorar
gh run watch
```

### 2. Testar Mobile

```bash
# Fazer commit
git add mobile/
git commit -m "feat: mobile changes"
git push origin main

# Monitorar
gh run watch
```

### 3. Testar Deploy Completo

```bash
# Fazer commit
git add .
git commit -m "deploy: complete changes"
git push origin main

# Monitorar
gh run view --log
```

---

## 📈 Monitoramento

### GitHub Actions

```
https://github.com/SEU-USUARIO/van-escolar/actions
```

### Ver Status

```bash
# Listar runs
gh run list

# Ver run específico
gh run view <run-id>

# Ver logs
gh run view <run-id> --log

# Download artifacts
gh run download <run-id> --name app-release
```

### Ver Releases

```
https://github.com/SEU-USUARIO/van-escolar/releases
```

---

## 🐛 Troubleshooting

### APK Não Builda

```bash
# Verificar keystore
gh secret list | grep ANDROID

# Re-configurar
base64 -w 0 mobile/van_escolar/android/van_escolar.keystore | \
  gh secret set ANDROID_KEYSTORE_BASE64 -b"$(cat)"
```

### Deploy Falha

```bash
# Ver logs
gh run view <run-id> --log | grep -A 10 "Deploy Backend"

# Testar SSH manual
ssh -i ~/.ssh/van_escolar_oci opc@<IP>

# Verificar Docker
ssh -i ~/.ssh/van_escolar_oci opc@<IP>
docker-compose ps
```

### Release Não Cria

```bash
# Verificar permissões
# Settings → Actions → General → Workflow permissions
# Marcar: Read and write permissions
```

---

## ✅ Checklist de Validação

- [ ] Todos os secrets configurados
- [ ] Environment production criado
- [ ] Workflow executou com sucesso
- [ ] Backend saudável (health check)
- [ ] APK gerada
- [ ] Release criada no GitHub
- [ ] Swagger acessível
- [ ] APK instalável

---

## 📞 Comandos Úteis

### Disparar Workflow

```bash
# Deploy completo
gh workflow run cd-deploy.yml -f build_apk=true

# Apenas backend
gh workflow run cd-deploy.yml -f build_apk=false

# Ver status
gh run list
gh run watch
```

### Download APK

```bash
# Listar artifacts
gh run download --name app-release

# Ou baixar da release
gh release download v1.0.<run_number>
```

### Ver Release

```bash
# Listar releases
gh release list

# Ver release específica
gh release view v1.0.<run_number>
```

---

## 🎉 Resultado Esperado

Após o pipeline completar:

```
✅ CI/CD PIPELINE COMPLETO!
============================================

🔷 Backend:
   Status: success
   API: http://129.150.100.100:8080
   Swagger: http://129.150.100.100:8080/docs

📱 Mobile APK:
   Status: success
   Release: https://github.com/user/repo/releases

============================================
🎉 SUCESSO TOTAL!
```

---

**Status:** ✅ **CI/CD Integrado Backend + APK**  
**Versão:** 2.0.0  
**Data:** Março 2026  
**Custo:** $0/mês
