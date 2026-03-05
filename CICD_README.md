# 🔄 CI/CD - Guia Rápido

## 🚀 Deploy Automático em 5 Passos

### Passo 1: Executar Setup Automático

```bash
# Navegar até a raiz do projeto
cd van-escolar

# Executar script de setup
chmod +x scripts/setup-cicd.sh
./scripts/setup-cicd.sh
```

O script vai:
- ✅ Verificar dependências
- ✅ Autenticar no GitHub
- ✅ Gerar JWT Secret e DB Password
- ✅ Configurar OCI credentials
- ✅ Configurar Docker Hub
- ✅ Configurar Firebase
- ✅ Adicionar todos os secrets no GitHub

### Passo 2: Criar Environments no GitHub

1. Acesse: https://github.com/SEU-USUARIO/van-escolar/settings/environments
2. Clique em **"New environment"**
3. Nome: `production`
4. Clique em **"Configure environment"**

### Passo 3: Adicionar Secrets Manuais

No GitHub: **Settings → Secrets and variables → Actions**

Adicionar:
```
OCI_INSTANCE_IP=<ip-da-sua-instancia-oci>
PRODUCTION_API_URL=http://<ip-da-sua-instancia-oci>:8080
ENV_PRODUCAO=<conteudo-do-arquivo-.env.producao>
```

### Passo 4: Fazer Push para Main

```bash
git add .
git commit -m "feat: configurar CI/CD completo"
git push origin main
```

### Passo 5: Monitorar Pipeline

Acesse: https://github.com/SEU-USUARIO/van-escolar/actions

O pipeline vai executar automaticamente:
1. ✅ **CI Backend** - Testes + Build Docker
2. ✅ **CI Mobile** - Testes + Build APK
3. ✅ **CD Infra** - Terraform (cria infraestrutura na OCI)
4. ✅ **CD Deploy** - Deploy da aplicação

---

## 📊 Workflows Configurados

| Workflow | Arquivo | Trigger | Ação |
|----------|---------|---------|------|
| **CI Backend** | `ci-backend.yml` | Push em `main` | Lint, Testes, Build Docker |
| **CI Mobile** | `ci-mobile.yml` | Push em `main` | Analyze, Testes, Build APK |
| **CD Infra** | `cd-infra.yml` | Push em `main` | Terraform Plan + Apply |
| **CD Deploy** | `cd-deploy.yml` | Após CD Infra | Deploy na OCI |

---

## 🔧 Comandos Úteis

### Ver Status dos Workflows

```bash
# Listar workflows
gh workflow list

# Listar runs
gh run list

# Ver run específico
gh run view <run-id>

# Ver logs
gh run view <run-id> --log
```

### Disparar Workflow Manualmente

```bash
# CI Backend
gh workflow run ci-backend.yml

# CI Mobile
gh workflow run ci-mobile.yml

# CD Deploy (manual)
gh workflow run cd-deploy.yml -f environment=production
```

### Cancelar Run

```bash
gh run cancel <run-id>
```

---

## 🐛 Troubleshooting

### Workflow Falha no Terraform

```bash
# Verificar secrets
gh secret list

# Testar OCI CLI local
oci iam compartment list --compartment-id-in-subtree=true

# Re-executar workflow
gh workflow run cd-infra.yml
```

### Workflow Falha no Deploy

```bash
# Verificar SSH
ssh -i ~/.ssh/van_escolar_oci opc@<IP>

# Ver logs do workflow
gh run view <run-id> --log

# Re-executar deploy
gh workflow run cd-deploy.yml -f environment=production
```

### APK Não Builda

```bash
# Verificar keystore
ls -la mobile/van_escolar/android/van_escolar.keystore

# Re-gerar base64
base64 -w 0 mobile/van_escolar/android/van_escolar.keystore | gh secret set ANDROID_KEYSTORE_BASE64 -b"$(cat)"

# Re-executar
gh workflow run ci-mobile.yml
```

---

## 📈 Monitoramento

### GitHub Actions

```
https://github.com/SEU-USUARIO/van-escolar/actions
```

### OCI Console

```
https://cloud.oracle.com/compute/instances
```

### Docker Hub

```
https://hub.docker.com/r/SEU-USUARIO/van-escolar-api
```

### Aplicação

```
http://<IP-OCI>:8080/health
http://<IP-OCI>:8080/docs
```

---

## ✅ Checklist de Validação

- [ ] Todos os secrets configurados no GitHub
- [ ] Environment `production` criado
- [ ] Workflow CI Backend executou com sucesso
- [ ] Workflow CI Mobile executou com sucesso
- [ ] Imagem Docker no Docker Hub
- [ ] APK gerado nas Releases
- [ ] Infraestrutura criada na OCI
- [ ] Aplicação rodando e saudável
- [ ] Swagger UI acessível

---

## 📞 Suporte

### Documentação Completa

- `CICD_COMPLETO.md` - Guia completo de CI/CD
- `DEPLOY_ORACLE_ADB.md` - Deploy com Oracle ADB
- `CONFIGURAR_SECRETS.md` - Configuração de secrets

### Links Úteis

- [GitHub Actions Docs](https://docs.github.com/en/actions)
- [Terraform OCI Provider](https://registry.terraform.io/providers/oracle/oci/latest/docs)
- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/)

---

**Status:** ✅ **CI/CD Configurado**  
**Última Atualização:** Março 2026  
**Versão:** 1.0.0
