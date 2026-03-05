# 🚀 Guia Completo de Deploy em Produção

## 📋 Visão Geral

Este guia cobre todo o processo de deploy da aplicação Van Escolar em produção:
1. **Backend Python/FastAPI** na Oracle Cloud Infrastructure (OCI)
2. **Mobile Flutter** (APK Android)
3. **Firebase Cloud Messaging** para notificações push
4. **Configuração de todos os perfis** (Empresa, Motorista, Responsável)

---

## 📁 Pré-requisitos

### 1. Contas e Acessos

- [ ] **Oracle Cloud** - Conta Free Tier ativa
- [ ] **Firebase Console** - Projeto criado e configurado
- [ ] **Domínio ou IP Público** - Para acessar a API
- [ ] **SSH Key** - Para acessar a instância OCI

### 2. Ferramentas Instaladas

```bash
# Terraform
terraform version  # >= 1.0.0

# OCI CLI
oci --version

# Docker
docker --version
docker-compose --version

# Flutter
flutter doctor

# Python
python --version  # >= 3.11
```

---

## 🔥 Configuração do Firebase (OBRIGATÓRIO)

### Passo 1: Acessar Firebase Console

1. Acesse: https://console.firebase.google.com/
2. Selecione seu projeto: `van-escolar-46ed7`

### Passo 2: Gerar Service Account (Backend)

1. Clique em ⚙️ **Settings** → **Project settings**
2. Vá em **Service accounts**
3. Clique em **Generate new private key**
4. Salve o arquivo JSON como `firebase-service-account.json`
5. **NÃO compartilhe este arquivo** (contém credenciais sensíveis)

### Passo 3: Configurar Android App

1. Em **Project settings** → **Your apps**
2. Selecione o app Android: `com.example.van_escolar`
3. Baixe o arquivo `google-services.json`
4. Este arquivo pode ser commitado (é público)

### Passo 4: Habilitar Cloud Messaging

1. No menu lateral: **Engage** → **Cloud Messaging**
2. Se não estiver habilitado, clique em **Get started**
3. Aceite os termos

### Passo 5: Configurar Web Push Certificates (Opcional)

1. **Project settings** → **Cloud Messaging**
2. Em **Web Push certificates**, clique em **Generate key pair**
3. Salve as credenciais

---

## 🏗️ Deploy do Backend na Oracle OCI

### Opção A: Usando Terraform (Recomendado)

#### Passo 1: Preparar Variáveis

```bash
cd terraform

# Copiar arquivo de exemplo
cp terraform.tfvars.example terraform.tfvars

# Editar com suas informações
nano terraform.tfvars
```

**Conteúdo do terraform.tfvars:**
```hcl
# OCI Configuration
region = "sa-saopaulo-1"
compartment_id = "ocid1.compartment.oc1..xxxxx"

# Instance Configuration
instance_shape = "VM.Standard.A1.Flex"
ocpus = 2
memory_in_gbs = 12

# Application Configuration
app_port = 8080
db_driver = "sqlite"
jwt_secret = "GERAR_UMA_CHAVE_FORTE_AQUI"

# Firebase
firebase_project_id = "van-escolar-46ed7"
```

#### Passo 2: Gerar OCI API Key

```bash
# Criar diretório
mkdir -p ~/.oci

# Gerar chave privada
openssl genrsa -out ~/.oci/oci_api_key.pem 2048

# Configurar permissões
chmod 600 ~/.oci/oci_api_key.pem

# Gerar fingerprint
openssl rsa -pubout -outform DER -in ~/.oci/oci_api_key.pem | openssl md5 -c

# Copiar chave pública
cat ~/.oci/oci_api_key.pem.pub
```

#### Passo 3: Adicionar Chave no OCI Console

1. Acesse: https://cloud.oracle.com/
2. Profile → **User Settings** → **API Keys**
3. Clique em **Add API Key**
4. Selecione **Paste public keys**
5. Cole o conteúdo de `~/.oci/oci_api_key.pem.pub`
6. Copie o **Fingerprint** gerado

#### Passo 4: Configurar OCI CLI

```bash
# Criar arquivo de configuração
nano ~/.oci/config

# Conteúdo:
[DEFAULT]
user=ocid1.user.oc1..xxxxx
fingerprint=xx:xx:xx:xx:xx:xx:xx:xx
key_file=~/.oci/oci_api_key.pem
tenancy=ocid1.tenancy.oc1..xxxxx
region=sa-saopaulo-1
```

#### Passo 5: Executar Terraform

```bash
cd terraform

# Inicializar
terraform init

# Planejar deploy
terraform plan -out=tfplan

# Aplicar deploy
terraform apply tfplan

# Aguardar conclusão (5-10 minutos)
```

#### Passo 6: Verificar Outputs

```bash
# Ver IP público da instância
terraform output instance_public_ip

# Ver URL da API
terraform output api_url

# Ver URL do Swagger
terraform output swagger_url
```

### Opção B: Deploy Manual

#### Passo 1: Acessar Instância via SSH

```bash
# Obter IP público no Console OCI
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>
```

#### Passo 2: Instalar Docker

```bash
# Atualizar sistema
sudo yum update -y

# Instalar Docker
sudo yum install -y docker

# Iniciar Docker
sudo systemctl start docker
sudo systemctl enable docker

# Adicionar usuário ao grupo docker
sudo usermod -a -G docker opc

# Sair e entrar novamente
exit
```

#### Passo 3: Clonar Repositório

```bash
# Acessar instância
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Clonar repositório
git clone https://github.com/seu-usuario/van-escolar.git
cd van-escolar

# Ou copiar arquivos via SCP
scp -i ~/.ssh/van_escolar_oci -r python/ opc@<IP_PUBLICO>:/home/opc/van-escolar/
```

#### Passo 4: Configurar Variáveis de Ambiente

```bash
cd /home/opc/van-escolar/python

# Criar arquivo .env
nano .env

# Conteúdo:
APP_PORT=8080
DB_DRIVER=sqlite
DB_DSN=/home/opc/van-escolar/python/van_escolar.db
JWT_SECRET=sua-chave-secreta-muito-forte-gerada-aqui
FIREBASE_CREDENTIALS_PATH=/home/opc/van-escolar/python/firebase-service-account.json
```

#### Passo 5: Copiar Firebase Service Account

```bash
# Do seu computador local
scp -i ~/.ssh/van_escolar_oci \
  firebase-service-account.json \
  opc@<IP_PUBLICO>:/home/opc/van-escolar/python/

# Definir permissões seguras
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>
chmod 600 /home/opc/van-escolar/python/firebase-service-account.json
```

#### Passo 6: Criar Docker Compose

```bash
cd /home/opc/van-escolar/python

# Criar docker-compose.yml
nano docker-compose.yml

# Conteúdo:
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8080:8080"
    environment:
      - APP_PORT=8080
      - DB_DRIVER=sqlite
      - DB_DSN=/app/van_escolar.db
      - JWT_SECRET=${JWT_SECRET}
      - FIREBASE_CREDENTIALS_PATH=/app/firebase-service-account.json
    volumes:
      - ./van_escolar.db:/app/van_escolar.db
      - ./firebase-service-account.json:/app/firebase-service-account.json
    restart: unless-stopped
    networks:
      - van_escolar_network

networks:
  van_escolar_network:
    driver: bridge
```

#### Passo 7: Build e Deploy

```bash
cd /home/opc/van-escolar/python

# Build da imagem
docker-compose build

# Iniciar containers
docker-compose up -d

# Ver logs
docker-compose logs -f api

# Verificar se está rodando
curl http://localhost:8080/health
```

#### Passo 8: Configurar Nginx (Opcional mas Recomendado)

```bash
# Instalar Nginx
sudo yum install -y nginx

# Criar configuração
sudo nano /etc/nginx/conf.d/van_escolar.conf

# Conteúdo:
server {
    listen 80;
    server_name seu-dominio.com;

    location / {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    client_max_body_size 10M;
}

# Testar configuração
sudo nginx -t

# Reiniciar Nginx
sudo systemctl restart nginx
sudo systemctl enable nginx
```

#### Passo 9: Configurar Security Lists no OCI

1. Acesse OCI Console → **Networking** → **VCN**
2. Clique em sua VCN → **Security Lists**
3. Adicione as seguintes regras de **Ingress**:
   - Porta 80 (HTTP) - 0.0.0.0/0
   - Porta 443 (HTTPS) - 0.0.0.0/0
   - Porta 8080 (API) - 0.0.0.0/0
   - Porta 22 (SSH) - SEU_IP/32 (apenas seu IP)

---

## 📱 Build do APK Flutter

### Passo 1: Configurar URL da API

No arquivo `mobile/van_escolar/lib/core/firebase/firebase_config.dart`:

```dart
// Alterar linha 11:
static const String apiBaseUrl = 'http://SEU_IP_OCI_OU_DOMINIO:8080';

// Ou usar variável de ambiente:
static const String apiBaseUrl = String.fromEnvironment(
  'API_URL',
  defaultValue: 'http://SEU_IP_OCI_OU_DOMINIO:8080',
);
```

### Passo 2: Configurar Android Keystore

#### 2.1: Gerar Keystore

```bash
cd mobile/van_escolar/android

# Gerar keystore
keytool -genkey -v -keystore van_escolar.keystore \
  -alias van_escolar \
  -keyalg RSA -keysize 2048 -validity 10000

# Anotar senha e dados
```

#### 2.2: Configurar build.gradle

Editar `mobile/van_escolar/android/app/build.gradle.kts`:

```kotlin
android {
    ...
    
    signingConfigs {
        create("release") {
            storeFile = file("van_escolar.keystore")
            storePassword = "SUA_SENHA"
            keyAlias = "van_escolar"
            keyPassword = "SUA_SENHA"
        }
    }
    
    buildTypes {
        release {
            signingConfig = signingConfigs.getByName("release")
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
    }
}
```

#### 2.3: Criar key.properties

```bash
# Criar arquivo
nano mobile/van_escolar/android/key.properties

# Conteúdo:
storePassword=SUA_SENHA
keyPassword=SUA_SENHA
keyAlias=van_escolar
storeFile=../van_escolar.keystore
```

### Passo 3: Build do APK

```bash
cd mobile/van_escolar

# Limpar build anterior
flutter clean

# Obter dependências
flutter pub get

# Build de release
flutter build apk --release

# Ou build com flavor
flutter build apk --release --dart-define=API_URL=http://SEU_IP:8080

# APK será gerado em:
# build/app/outputs/flutter-apk/app-release.apk
```

### Passo 4: Build do App Bundle (Recomendado para Play Store)

```bash
cd mobile/van_escolar

# Build do App Bundle
flutter build appbundle --release

# AAB será gerado em:
# build/app/outputs/bundle/release/app-release.aab
```

---

## 🧪 Testes de Validação

### Teste 1: Health Check

```bash
# Testar endpoint de saúde
curl http://SEU_IP_OCI:8080/health

# Esperado:
# {"status": "healthy", "timestamp": "2024-01-20T10:30:00Z"}
```

### Teste 2: Swagger UI

```bash
# Acessar no navegador
http://SEU_IP_OCI:8080/docs

# Verificar se todos os endpoints estão listados
```

### Teste 3: Registro de Usuário

```bash
# Registrar Empresa
curl -X POST http://SEU_IP_OCI:8080/api/auth/register/empresa \
  -H "Content-Type: application/json" \
  -d '{
    "email": "empresa@teste.com",
    "senha": "Senha@123",
    "nome": "Empresa Teste LTDA",
    "cnpj": "12.345.678/0001-90"
  }'

# Registrar Responsável
curl -X POST http://SEU_IP_OCI:8080/api/auth/register/responsavel \
  -H "Content-Type: application/json" \
  -d '{
    "email": "responsavel@teste.com",
    "senha": "Senha@123",
    "nome": "Maria Silva",
    "cpf": "123.456.789-00",
    "telefone": "(11) 98765-4321"
  }'

# Registrar Motorista
curl -X POST http://SEU_IP_OCI:8080/api/auth/register/motorista \
  -H "Content-Type: application/json" \
  -d '{
    "email": "motorista@teste.com",
    "senha": "Senha@123",
    "nome": "João Santos",
    "cpf": "987.654.321-00",
    "cnh": "12345678900"
  }'
```

### Teste 4: Login e Token

```bash
# Login
curl -X POST http://SEU_IP_OCI:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "login": "empresa@teste.com",
    "senha": "Senha@123"
  }'

# Copiar token da resposta
```

### Teste 5: Pré-Cadastro (Empresa)

```bash
# Obter token primeiro
TOKEN=$(curl -s -X POST http://SEU_IP_OCI:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"login":"empresa@teste.com","senha":"Senha@123"}' | \
  python -c "import sys, json; print(json.load(sys.stdin)['token'])")

# Obter empresa_id do perfil
EMPRESA_ID=$(curl -s http://SEU_IP_OCI:8080/api/auth/me \
  -H "Authorization: Bearer $TOKEN" | \
  python -c "import sys, json; print(json.load(sys.stdin)['empresa_id'])")

# Pré-cadastrar Motorista
curl -X POST http://SEU_IP_OCI:8080/api/auth/empresa/$EMPRESA_ID/pre-cadastro/motorista \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "nome": "Motorista Teste",
    "cpf": "111.222.333-44",
    "cnh": "98765432100",
    "telefone": "(11) 91234-5678"
  }'

# Pré-cadastrar Responsável
curl -X POST http://SEU_IP_OCI:8080/api/auth/empresa/$EMPRESA_ID/pre-cadastro/responsavel \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "nome": "Responsável Teste",
    "cpf": "222.333.444-55",
    "telefone": "(11) 92345-6789"
  }'
```

### Teste 6: Notificações Push

```bash
# 1. Instalar APK no celular
# 2. Fazer login com usuário
# 3. Obter token FCM do dispositivo (via logcat)

# 4. Registrar token FCM
curl -X POST http://SEU_IP_OCI:8080/api/notificacoes/register-fcm-token \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"token": "FCM_TOKEN_DO_DISPOSITIVO"}'

# 5. Enviar notificação de teste
curl -X POST "http://SEU_IP_OCI:8080/api/notificacoes/send-test?token=FCM_TOKEN" \
  -H "Authorization: Bearer $TOKEN"

# 6. Verificar se notificação chegou no celular
```

### Teste 7: Gestão de Rota (Motorista)

```bash
# Login como motorista
curl -X POST http://SEU_IP_OCI:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"login":"motorista@teste.com","senha":"Senha@123"}'

# Listar crianças da van
curl -X GET "http://SEU_IP_OCI:8080/api/motoristas/MOTORISTA_ID/van/criancas?van_id=VAN_ID" \
  -H "Authorization: Bearer $TOKEN"
```

### Teste 8: Notificação de Ausência (Responsável)

```bash
# Login como responsável
curl -X POST http://SEU_IP_OCI:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"login":"responsavel@teste.com","senha":"Senha@123"}'

# Enviar notificação de ausência
curl -X POST http://SEU_IP_OCI:8080/api/responsaveis/notificar-ausencia \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "crianca_id": "CRIANCA_ID",
    "motorista_id": "MOTORISTA_ID",
    "data": "2024-01-25",
    "tipo": "ambos",
    "motivo": "Médico",
    "observacoes": "Consulta marcada"
  }'
```

---

## 🔐 Configurações de Segurança

### 1. Firewall e Security Lists

```bash
# No OCI Console, configurar Security Lists:
# - Porta 80: 0.0.0.0/0 (HTTP)
# - Porta 443: 0.0.0.0/0 (HTTPS)
# - Porta 8080: 0.0.0.0/0 (API)
# - Porta 22: SEU_IP/32 (SSH - apenas seu IP)
```

### 2. HTTPS com Let's Encrypt (Recomendado)

```bash
# Instalar Certbot
sudo yum install -y certbot python3-certbot-nginx

# Gerar certificado
sudo certbot --nginx -d seu-dominio.com

# Renovar automaticamente
sudo crontab -e

# Adicionar linha:
0 3 * * * certbot renew --quiet
```

### 3. Variáveis de Ambiente Seguras

```bash
# No servidor de produção
nano /etc/environment

# Adicionar:
JWT_SECRET=sua-chave-secreta-muito-forte
FIREBASE_PROJECT_ID=van-escolar-46ed7
DB_PASSWORD=senha-forte-do-banco

# Recarregar
source /etc/environment
```

### 4. Backup Automático

```bash
# Criar script de backup
sudo nano /usr/local/bin/backup-van-escolar.sh

# Conteúdo:
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
cp /home/opc/van-escolar/python/van_escolar.db /backups/van_escolar_$DATE.db
find /backups -name "*.db" -mtime +7 -delete

# Tornar executável
sudo chmod +x /usr/local/bin/backup-van-escolar.sh

# Agendar no cron
sudo crontab -e

# Adicionar linha (backup diário às 3am):
0 3 * * * /usr/local/bin/backup-van-escolar.sh
```

---

## 📊 Monitoramento

### 1. Logs da Aplicação

```bash
# Ver logs em tempo real
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>
cd /home/opc/van-escolar/python
docker-compose logs -f api

# Ou logs do Nginx
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### 2. Health Check Automatizado

```bash
# Criar script de monitoramento
sudo nano /usr/local/bin/check-van-escolar.sh

# Conteúdo:
#!/bin/bash
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8080/health)
if [ "$RESPONSE" != "200" ]; then
    echo "API está fora do ar!" | mail -s "Alerta: Van Escolar" admin@empresa.com
    docker-compose restart api
fi

# Agendar verificação a cada 5 minutos
*/5 * * * * /usr/local/bin/check-van-escolar.sh
```

### 3. Métricas de Uso

```bash
# Acessar logs de requisições
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>
sudo grep "POST /api/auth/login" /var/log/nginx/access.log | wc -l
sudo grep "POST /api/notificacoes" /var/log/nginx/access.log | wc -l
```

---

## 🐛 Troubleshooting

### Problema 1: API não responde

```bash
# Verificar se container está rodando
docker-compose ps

# Ver logs
docker-compose logs api

# Reiniciar
docker-compose restart api

# Verificar porta
netstat -tlnp | grep 8080
```

### Problema 2: Notificações não chegam

```bash
# 1. Verificar se firebase-service-account.json existe
ls -la /home/opc/van-escolar/python/firebase-service-account.json

# 2. Verificar permissões
chmod 600 /home/opc/van-escolar/python/firebase-service-account.json

# 3. Verificar logs do Firebase
docker-compose logs api | grep -i firebase

# 4. Testar endpoint de notificação
curl -X POST http://localhost:8080/api/notificacoes/send-test?token=TEST_TOKEN
```

### Problema 3: APK não conecta na API

```bash
# 1. Verificar se URL está correta no código
grep "apiBaseUrl" mobile/van_escolar/lib/core/firebase/firebase_config.dart

# 2. Testar do celular
# Instalar app de teste de API e fazer request

# 3. Verificar Security Lists no OCI
# Liberar porta 8080 para 0.0.0.0/0

# 4. Verificar firewall do servidor
sudo iptables -L -n | grep 8080
```

### Problema 4: Build do APK falha

```bash
# 1. Limpar cache
flutter clean
flutter pub get

# 2. Verificar Flutter
flutter doctor

# 3. Verificar keystore
ls -la mobile/van_escolar/android/van_escolar.keystore

# 4. Verificar build.gradle
cat mobile/van_escolar/android/app/build.gradle.kts
```

---

## 📋 Checklist Final de Deploy

### Backend (OCI)

- [ ] Instância OCI criada e acessível via SSH
- [ ] Docker instalado e rodando
- [ ] Repositório clonado/copiado
- [ ] Arquivo `.env` configurado
- [ ] `firebase-service-account.json` copiado
- [ ] Docker Compose configurado
- [ ] Container rodando (`docker-compose ps`)
- [ ] Health check respondendo
- [ ] Security Lists configuradas no OCI
- [ ] Nginx configurado (opcional)
- [ ] HTTPS configurado (opcional)
- [ ] Backup automático agendado

### Mobile (Flutter)

- [ ] URL da API atualizada no código
- [ ] Keystore gerado
- [ ] build.gradle configurado
- [ ] APK gerado (`flutter build apk --release`)
- [ ] APK testado em dispositivo físico
- [ ] Notificações push funcionando
- [ ] Todos os perfis testados (Empresa, Motorista, Responsável)

### Firebase

- [ ] Service Account gerada
- [ ] `firebase-service-account.json` no backend
- [ ] `google-services.json` no mobile
- [ ] Cloud Messaging habilitado
- [ ] Tokens FCM sendo registrados
- [ ] Notificações sendo enviadas e recebidas

### Testes

- [ ] Health check: `/health`
- [ ] Registro de usuários
- [ ] Login e obtenção de token
- [ ] Pré-cadastro (Empresa)
- [ ] Notificação de ausência (Responsável)
- [ ] Gestão de rota (Motorista)
- [ ] Notificações push funcionando

---

## 📞 Suporte e Manutenção

### Logs e Monitoramento

```bash
# Acessar servidor
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Ver logs da API
cd /home/opc/van-escolar/python
docker-compose logs -f

# Ver uso de recursos
docker stats

# Ver espaço em disco
df -h
```

### Atualizações

```bash
# Acessar servidor
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>

# Parar containers
cd /home/opc/van-escolar/python
docker-compose down

# Atualizar código
git pull

# Rebuild e restart
docker-compose build
docker-compose up -d

# Ver logs
docker-compose logs -f
```

### Backup e Restore

```bash
# Fazer backup manual
ssh -i ~/.ssh/van_escolar_oci opc@<IP_PUBLICO>
scp -i ~/.ssh/van_escolar_oci \
  opc@<IP_PUBLICO>:/home/opc/van-escolar/python/van_escolar.db \
  ./backup_van_escolar.db

# Restaurar backup
scp -i ~/.ssh/van_escolar_oci \
  ./backup_van_escolar.db \
  opc@<IP_PUBLICO>:/home/opc/van-escolar/python/van_escolar.db

# Reiniciar API
docker-compose restart api
```

---

**Status:** ✅ **Guia Completo de Deploy**  
**Versão:** 1.0.0  
**Data:** Março 2026  
**Próxima Revisão:** Após primeiro deploy em produção
