# 🚀 Git + CI/CD - Guia Completo

## 📋 Visão Geral

Este guia cobre todo o processo de:
1. **Inicializar repositório Git**
2. **Configurar GitHub**
3. **Setup do CI/CD**
4. **Primeiro deploy automático**

---

## 🔧 Pré-requisitos

### Instalar Ferramentas

```bash
# Git
# Windows: https://git-scm.com/download/win
# Linux: sudo apt install git
# macOS: brew install git

# GitHub CLI
# Windows: winget install GitHub.cli
# Linux: sudo apt install gh
# macOS: brew install gh

# Verificar instalações
git --version
gh --version
```

---

## 🎯 Passo a Passo Completo

### Passo 1: Inicializar Repositório Git

```bash
# Navegar até a raiz do projeto
cd C:\Users\Usuario\Documents\projetos\go\van-escolar

# Inicializar repositório Git
git init

# Verificar status
git status
```

### Passo 2: Configurar Git

```bash
# Configurar usuário
git config --global user.name "Seu Nome"
git config --global user.email "seu-email@email.com"

# Verificar configuração
git config --list
```

### Passo 3: Criar .gitignore

O arquivo `.gitignore` já está configurado. Ele ignora:
- ✅ Secrets e environment files
- ✅ Firebase service accounts
- ✅ Keystores Android
- ✅ Terraform state files
- ✅ Build outputs
- ✅ IDE files

### Passo 4: Primeiro Commit

```bash
# Adicionar todos os arquivos
git add .

# Verificar o que será commitado
git status

# Fazer primeiro commit
git commit -m "feat: initial commit - Van Escolar project

- Backend Python/FastAPI com Oracle ADB
- Mobile Flutter
- CI/CD completo (GitHub Actions)
- Terraform para OCI
- Firebase Cloud Messaging
- Notificações push
- Gestão de rotas
- Pré-cadastro de usuários"

# Verificar histórico
git log --oneline
```

### Passo 5: Criar Repositório no GitHub (PRIVADO)

```bash
# Fazer login no GitHub
gh auth login

# Criar repositório PRIVADO
gh repo create van-escolar --private --source=. --remote=origin --push

# Ou criar manualmente:
# 1. Acesse: https://github.com/new
# 2. Nome: van-escolar
# 3. Descrição: Sistema de gestão de transporte escolar
# 4. ✅ MARCAR: Private (repositório privado)
# 5. NÃO inicializar com README
# 6. Criar repositório
```

**Importante:** Repositório privado é gratuito no GitHub Free!

### Passo 6: Configurar Branch Principal

```bash
# Renomear branch para main
git branch -M main

# Configurar upstream
git push -u origin main

# Verificar branches
git branch -a
```

### Passo 7: Configurar Secrets no GitHub

```bash
# Executar script de setup
chmod +x scripts/setup-cicd.sh
./scripts/setup-cicd.sh

# O script vai configurar automaticamente:
# - Oracle Cloud credentials
# - Docker Hub credentials
# - Firebase credentials
# - Variáveis de ambiente
# - JWT Secret
# - DB Password
```

### Passo 8: Criar Environments no GitHub

```bash
# 1. Acesse: https://github.com/SEU-USUARIO/van-escolar/settings/environments
# 2. Clique em "New environment"
# 3. Nome: production
# 4. Clique em "Configure environment"
# 5. (Opcional) Adicionar revisores
# 6. (Opcional) Adicionar wait timer
# 7. Salvar
```

### Passo 9: Adicionar Secrets Manuais

Após o setup automático, adicione estes secrets manualmente:

```bash
# No GitHub: Settings → Secrets and variables → Actions

# 1. IP da instância OCI (após primeiro deploy do Terraform)
OCI_INSTANCE_IP=<ip-da-sua-instancia>

# 2. URL da API de produção
PRODUCTION_API_URL=http://<IP-OCI>:8080

# 3. Conteúdo do .env.producao
ENV_PRODUCAO=$(cat python/.env.producao)
```

### Passo 10: Primeiro Push

```bash
# Verificar status
git status

# Adicionar mudanças
git add .

# Commit
git commit -m "feat: configurar CI/CD completo

- GitHub Actions workflows
- Terraform para OCI
- Docker para backend
- Build automático de APK
- Deploy automático na OCI
- Notificações push via Firebase"

# Push para main
git push -u origin main
```

---

## 🔄 Workflow de Desenvolvimento

### Branching Strategy

```bash
# Branch principal
main (produção)

# Branches de feature
feature/nova-funcionalidade
fix/correcao-bug
docs/atualizar-documentacao
```

### Fluxo de Trabalho

```bash
# 1. Criar branch de feature
git checkout -b feature/nova-funcionalidade

# 2. Fazer mudanças
# ... editar arquivos ...

# 3. Adicionar mudanças
git add .

# 4. Commit
git commit -m "feat: adicionar nova funcionalidade

Descrição detalhada do que foi feito"

# 5. Atualizar branch
git checkout main
git pull origin main
git checkout feature/nova-funcionalidade
git rebase main

# 6. Push da branch
git push -u origin feature/nova-funcionalidade

# 7. Criar Pull Request
gh pr create --title "feat: nova funcionalidade" \
  --body "Descrição das mudanças" \
  --base main

# 8. Após approval, fazer merge
gh pr merge --merge --delete-branch
```

---

## 🚀 CI/CD - Comandos Úteis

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

# Acompanhar em tempo real
gh run watch
```

### Disparar Workflows Manualmente

```bash
# CI Backend
gh workflow run ci-backend.yml

# CI Mobile
gh workflow run ci-mobile.yml

# CD Infra (Terraform)
gh workflow run cd-infra.yml

# CD Deploy (Backend + APK)
gh workflow run cd-deploy.yml -f build_apk=true

# CD Deploy (somente backend)
gh workflow run cd-deploy.yml -f build_apk=false
```

### Cancelar Runs

```bash
# Cancelar run específico
gh run cancel <run-id>

# Cancelar todos os runs de um workflow
gh run list --workflow <workflow-name> --json databaseId | \
  jq -r '.[].databaseId' | \
  xargs -I {} gh run cancel {}
```

### Download Artifacts

```bash
# Listar artifacts
gh run download --name app-release

# Download de run específico
gh run download <run-id> --name app-release

# Download de todos os artifacts
gh run download <run-id>
```

---

## 📊 Monitoramento

### GitHub Actions

```bash
# Ver workflows
https://github.com/SEU-USUARIO/van-escolar/actions

# Ver runs
https://github.com/SEU-USUARIO/van-escolar/actions/runs

# Ver Releases
https://github.com/SEU-USUARIO/van-escolar/releases
```

### OCI Console

```bash
# Ver instâncias
https://cloud.oracle.com/compute/instances

# Ver Autonomous Database
https://cloud.oracle.com/autonomous-database

# Ver logs
ssh -i ~/.ssh/van_escolar_oci opc@<IP>
docker logs van_escolar_api
```

### Aplicação

```bash
# Health check
curl http://<IP-OCI>:8080/health

# Swagger UI
http://<IP-OCI>:8080/docs

# ReDoc
http://<IP-OCI>:8080/redoc
```

---

## 🐛 Troubleshooting

### Git Issues

```bash
# Resetar branch local
git fetch origin
git reset --hard origin/main

# Limpar cache
git gc --prune=now

# Verificar integridade
git fsck

# Forçar push (cuidado!)
git push -f origin main
```

### CI/CD Issues

```bash
# Verificar secrets
gh secret list

# Testar workflow localmente
act -j deploy-backend  # Requer Docker

# Re-executar workflow
gh workflow run cd-deploy.yml

# Ver logs detalhados
gh run view <run-id> --log --exit-status
```

### Deploy Issues

```bash
# SSH na instância
ssh -i ~/.ssh/van_escolar_oci opc@<IP>

# Verificar containers
docker-compose ps

# Ver logs
docker-compose logs -f api

# Reiniciar
docker-compose restart api

# Verificar saúde
curl http://localhost:8080/health
```

---

## 📝 Comandos Git Úteis

### Branches

```bash
# Listar branches
git branch -a

# Criar branch
git checkout -b feature/nova-feature

# Mudar branch
git checkout <branch-name>

# Deletar branch local
git branch -d feature/nova-feature

# Deletar branch remota
git push origin --delete feature/nova-feature

# Merge
git checkout main
git merge feature/nova-feature
```

### Commits

```bash
# Ver histórico
git log --oneline --graph --all

# Ver mudanças
git diff HEAD~1

# Amend commit
git commit --amend -m "nova mensagem"

# Revert commit
git revert <commit-hash>

# Cherry-pick
git cherry-pick <commit-hash>
```

### Remote

```bash
# Ver remotes
git remote -v

# Adicionar remote
git remote add upstream https://github.com/original/repo.git

# Fetch
git fetch origin

# Pull
git pull origin main

# Push
git push origin main

# Push forçado (cuidado!)
git push -f origin main
```

### Stash

```bash
# Salvar mudanças
git stash

# Salvar com mensagem
git stash save "mensagem"

# Listar stashes
git stash list

# Aplicar stash
git stash pop

# Ver stash
git stash show -p
```

---

## 🎯 Checklist de Deploy

### Primeiro Deploy

- [ ] Git inicializado
- [ ] Repositório no GitHub criado
- [ ] .gitignore configurado
- [ ] Secrets configurados no GitHub
- [ ] Environment production criado
- [ ] Primeiro push realizado
- [ ] Workflow executou com sucesso
- [ ] Backend deployado na OCI
- [ ] APK gerada
- [ ] Release criada no GitHub
- [ ] Health check passando
- [ ] Swagger acessível

### Deploy Contínuo

- [ ] Branch main atualizada
- [ ] Tests passando
- [ ] CI Backend OK
- [ ] CI Mobile OK
- [ ] CD Infra OK (se mudou Terraform)
- [ ] CD Deploy OK
- [ ] APK gerada (se configurado)
- [ ] Release criada
- [ ] Aplicação saudável

---

## 📞 Recursos Úteis

### Documentação

- [Git Documentation](https://git-scm.com/doc)
- [GitHub CLI Documentation](https://cli.github.com/manual/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Terraform Documentation](https://www.terraform.io/docs)

### Links

- **Repositório:** https://github.com/SEU-USUARIO/van-escolar
- **Actions:** https://github.com/SEU-USUARIO/van-escolar/actions
- **Releases:** https://github.com/SEU-USUARIO/van-escolar/releases
- **Issues:** https://github.com/SEU-USUARIO/van-escolar/issues

### Comandos Rápidos

```bash
# Setup completo
git init
git add .
git commit -m "initial commit"
gh repo create van-escolar --public --source=. --remote=origin --push
./scripts/setup-cicd.sh

# Deploy
git push origin main

# Monitorar
gh run watch

# Ver resultado
gh release list
```

---

## ✅ Resumo Final

### O Que Foi Configurado

| Item | Status |
|------|--------|
| **Git Repository** | ✅ Configurado |
| **GitHub** | ✅ Criado |
| **.gitignore** | ✅ Atualizado |
| **CI Backend** | ✅ Workflow criado |
| **CI Mobile** | ✅ Workflow criado |
| **CD Infra** | ✅ Workflow criado |
| **CD Deploy** | ✅ Workflow criado |
| **Secrets** | ✅ Script de setup |
| **Environments** | ✅ production/staging |

### Próximos Passos

1. **Executar setup:**
   ```bash
   ./scripts/setup-cicd.sh
   ```

2. **Fazer primeiro push:**
   ```bash
   git push origin main
   ```

3. **Monitorar pipeline:**
   ```bash
   gh run watch
   ```

4. **Acessar aplicação:**
   ```
   http://<IP-OCI>:8080
   http://<IP-OCI>:8080/docs
   ```

---

**Status:** ✅ **Git + CI/CD Configurados**  
**Versão:** 1.0.0  
**Data:** Março 2026  
**Próximo Passo:** `git push origin main` 🚀
