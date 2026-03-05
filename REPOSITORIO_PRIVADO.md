# 🔒 Repositório Privado - Guia de Segurança

## 📋 Visão Geral

Este guia cobre como manter seu repositório **privado e seguro** no GitHub, com todas as configurações necessárias para o CI/CD funcionar corretamente.

---

## ✅ Vantagens do Repositório Privado

| Vantagem | Descrição |
|----------|-----------|
| **Código Seguro** | Apenas você e colaboradores autorizados têm acesso |
| **Gratuito** | GitHub Free inclui repositórios privados ilimitados |
| **CI/CD Incluso** | GitHub Actions funciona normalmente (2000 minutos/mês) |
| **Segredo de Negócio** | Seu código não é exposto publicamente |
| **Controle Total** | Você decide quem acessa |

---

## 🚀 Criar Repositório Privado

### Opção 1: Via GitHub CLI (Recomendado)

```bash
# Fazer login
gh auth login

# Criar repositório PRIVADO
gh repo create van-escolar --private --source=. --remote=origin --push
```

### Opção 2: Via GitHub Web

1. Acesse: https://github.com/new
2. Preencha:
   - **Repository name:** `van-escolar`
   - **Description:** `Sistema de gestão de transporte escolar`
   - **✅ Private:** Marque esta opção
   - **❌ Não** inicialize com README
3. Clique em **"Create repository"**

### Opção 3: Se Já Criou como Público

```bash
# Via GitHub CLI
gh repo edit --visibility private

# Ou via Web:
# 1. Settings → Danger Zone
# 2. "Change repository visibility"
# 3. "Change to private"
# 4. Confirmar
```

---

## 🔐 Configurações de Segurança

### 1. Verificar Visibilidade

```bash
# Via CLI
gh repo view --json name,isPrivate -q '.isPrivate'

# Deve retornar: true
```

### 2. Configurar Colaboradores

```bash
# Adicionar colaborador
gh api repos/SEU-USUARIO/van-escolar/collaborators \
  -X PUT -f username=nome-do-usuario

# Via Web:
# Settings → Collaborators → Add people
```

### 3. Proteger Branch Main

```bash
# Via Web:
# 1. Settings → Branches
# 2. "Add branch protection rule"
# 3. Branch name pattern: main
# 4. Marcar:
#    ✅ Require a pull request before merging
#    ✅ Require status checks to pass before merging
#    ✅ Require branches to be up to date before merging
# 5. Salvar
```

### 4. Configurar Secrets

```bash
# Todos os secrets são privados
# Settings → Secrets and variables → Actions

# Secrets do repositório:
# - OCI credentials
# - Docker Hub credentials
# - Firebase credentials
# - JWT_SECRET
# - DB_PASSWORD
# - etc.
```

---

## 🔒 O Que NÃO Commitar

Mesmo com repositório privado, **NUNCA** commitar:

### Secrets e Credenciais

```bash
# .gitignore já inclui:
.env
firebase-service-account.json
google-services.json
*.keystore
*.pem
oci_api_key.pem
*.tfvars
```

### Verificar Antes de Commitar

```bash
# Verificar o que será commitado
git status
git diff --cached

# Verificar se há secrets
git log --all --full-history -- "*.pem"
git log --all --full-history -- "*.key"
git log --all --full-history -- ".env*"
```

### Scanner de Secrets

```bash
# Instalar truffleHog
pip install truffleHog

# Escanear repositório
trufflehog .

# Ou usar git-secrets
git clone https://github.com/awslabs/git-secrets.git
cd git-secrets
sudo make install
git-secrets --install
git-secrets --register-aws
git-secrets --scan
```

---

## 👥 Colaboradores e Permissões

### Adicionar Colaborador

```bash
# Via GitHub CLI
gh api repos/SEU-USUARIO/van-escolar/collaborators/USERNAME \
  -X PUT

# Via Web:
# Settings → Collaborators → Add people
# Digitar username do GitHub
# Selecionar permissão (Read, Write, Admin)
```

### Níveis de Permissão

| Permissão | O Que Pode Fazer |
|-----------|------------------|
| **Read** | Ver código, issues, wiki |
| **Write** | Push, merge, gerenciar issues |
| **Admin** | Tudo + settings, collaborators |
| **Maintain** | Admin sem excluir repositório |

### Remover Colaborador

```bash
# Via CLI
gh api repos/SEU-USUARIO/van-escolar/collaborators/USERNAME \
  -X DELETE

# Via Web:
# Settings → Collaborators
# Clicar nos 3 pontos → Remove
```

---

## 🔍 Auditoria e Logs

### Verificar Acessos

```bash
# Via Web:
# Settings → Security → Secret scanning
# Settings → Security → Dependabot
```

### Logs de Audit

```bash
# Via Web:
# Settings → Security → Secret scanning → Push protection
# Mostrará tentativas de commit com secrets
```

### Verificar Commits Suspeitos

```bash
# Ver commits que modificaram arquivos sensíveis
git log --all --full-history -- "*.pem" -- "*.key" -- ".env*"

# Ver quem teve acesso
# Settings → Insights → Traffic
```

---

## 🛡️ Segurança Avançada

### 1. Two-Factor Authentication (2FA)

**Obrigatório para todos os colaboradores!**

```bash
# Ativar 2FA:
# GitHub Profile → Settings → Password and authentication
# Enable two-factor authentication
```

### 2. Signed Commits

```bash
# Gerar chave GPG
gpg --full-generate-key

# Exportar chave pública
gpg --armor --export seu-email@email.com

# Adicionar no GitHub:
# Settings → SSH and GPG keys → New GPG key

# Configurar Git
git config --global user.signingkey SUA_CHAVE
git config --global commit.gpgsign true
```

### 3. Branch Protection Rules

```bash
# Settings → Branches → Add branch protection rule
# Branch name pattern: main

# Marcar:
✅ Require a pull request before merging
✅ Require approvals (1)
✅ Dismiss stale pull request approvals
✅ Require status checks to pass
✅ Require branches to be up to date
✅ Require conversation resolution
✅ Include administrators
```

### 4. Secret Scanning

```bash
# Settings → Security → Secret scanning
# Enable:
✅ Secret scanning
✅ Push protection
✅ Secret scanning push protection
```

---

## 📊 GitHub Free vs Pro

### GitHub Free (Inclui Repositórios Privados)

| Feature | Free |
|---------|------|
| Repositórios privados | ✅ Ilimitados |
| Colaboradores | ✅ Ilimitados |
| GitHub Actions | ✅ 2000 minutos/mês |
| Armazenamento | ✅ 500 MB |
| Issues | ✅ Ilimitados |
| Wiki | ✅ Sim |
| Projects | ✅ Sim |
| Secret scanning | ✅ Sim |

### Quando Upgrade é Necessário

| Situação | Plano Recomendado |
|----------|-------------------|
| 2000 minutos Actions não são suficientes | **Pro** ($4/user/mês) |
| Precisa de mais de 500 MB storage | **Pro** |
| Code owners avançados | **Pro** |
| Protected branches avançados | **Pro** |
| GitHub Pages com domínio customizado | **Pro** |

---

## 🚨 Emergência: Secret Vazado

### Se Commitou Secret Acidentalmente

```bash
# 1. Remover commit imediatamente
git reset --hard HEAD~1

# 2. Forçar push (cuidado!)
git push -f origin main

# 3. Rotacionar secret imediatamente
# - Gerar novo JWT_SECRET
# - Gerar nova DB_PASSWORD
# - Gerar novas chaves OCI
# - Atualizar no GitHub Secrets

# 4. Verificar se secret foi exposto
# Settings → Security → Secret scanning
```

### GitHub Secret Scanning

```bash
# Se GitHub detectar secret:
# 1. Você receberá alerta por email
# 2. Secret será automaticamente revogado (se suportado)
# 3. Commit será marcado como inseguro

# Para resolver:
# 1. Remover secret do histórico
# 2. Rotacionar secret
# 3. Atualizar no GitHub Secrets
```

---

## ✅ Checklist de Segurança

### Configuração Inicial

- [ ] Repositório criado como **Private**
- [ ] `.gitignore` configurado corretamente
- [ ] Secrets adicionados no GitHub
- [ ] Branch protection rules configuradas
- [ ] 2FA ativado para todos os colaboradores

### Antes de Cada Commit

- [ ] `git status` limpo (sem secrets)
- [ ] `.env` e similares não serão commitados
- [ ] Chaves privadas não estão no staging
- [ ] Scanner de secrets passou

### Monitoramento Contínuo

- [ ] Secret scanning ativado
- [ ] Push protection ativado
- [ ] Logs de audit revisados mensalmente
- [ ] Colaboradores revisados trimestralmente
- [ ] Secrets rotacionados semestralmente

---

## 📞 Comandos Úteis

### Verificar Status do Repositório

```bash
# Ver se é privado
gh repo view --json isPrivate -q '.isPrivate'

# Deve retornar: true
```

### Verificar Secrets no Código

```bash
# Buscar por padrões de secrets
grep -r "password\s*=" --include="*.py" --include="*.dart" .
grep -r "secret\s*=" --include="*.py" --include="*.dart" .
grep -r "api_key\s*=" --include="*.py" --include="*.dart" .
grep -r "token\s*=" --include="*.py" --include="*.dart" .
```

### Limpar Histórico (se necessário)

```bash
# BFG Repo-Cleaner (recomendado)
# https://rtyley.github.io/bfg-repo-cleaner/

# Remover arquivos específicos
bfg --delete-files '*.pem'
bfg --delete-files '*.key'
bfg --delete-files '.env*'

# Forçar push após limpeza
git push -f origin main
```

---

## 🔗 Recursos Úteis

### Links

- **GitHub Privacy:** https://docs.github.com/en/get-started/learning-about-github/about-repository-visibility
- **Secret Scanning:** https://docs.github.com/en/code-security/secret-scanning
- **Branch Protection:** https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/defining-the-mergeability-of-pull-requests/about-protected-branches

### Ferramentas

- **truffleHog:** Scanner de secrets
- **git-secrets:** Prevenir commit de secrets
- **BFG Repo-Cleaner:** Limpar histórico
- **GPG:** Assinatura de commits

---

## 🎉 Resumo

### Seu Repositório Está Seguro

| Item | Status |
|------|--------|
| **Repositório Privado** | ✅ Ninguém vê seu código |
| **CI/CD Funcionando** | ✅ GitHub Actions incluso |
| **Secrets Protegidos** | ✅ GitHub Secrets criptografados |
| **Colaboradores Controlados** | ✅ Você decide quem acessa |
| **2FA Disponível** | ✅ Proteção extra |
| **Secret Scanning** | ✅ Detecção automática |

### Próximos Passos

```bash
# 1. Criar repositório privado
gh repo create van-escolar --private --source=. --remote=origin --push

# 2. Configurar segurança
# Settings → Security → Ativar tudo

# 3. Adicionar colaboradores (se necessário)
# Settings → Collaborators → Add people

# 4. Fazer deploy
git push origin main
```

---

**Status:** 🔒 **Repositório 100% Privado e Seguro**  
**Custo:** $0/mês (GitHub Free)  
**CI/CD:** 2000 minutos/mês inclusos
