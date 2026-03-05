# 🤖 Agente de Build APK Flutter - Van Escolar Mobile

## 📋 Visão Geral

Agente especializado em build, assinatura e distribuição do aplicativo Flutter (Android APK/AAB) para a aplicação Van Escolar, seguindo as melhores práticas de 2026.

---

## 🎯 Objetivo

Gerar builds de produção do aplicativo Flutter (`/mobile/van_escolar`) para:
- **APK:** Instalação direta em dispositivos Android
- **AAB:** Publicação na Google Play Store
- **Debug:** Desenvolvimento e testes

---

## 📱 Informações do App

```yaml
# pubspec.yaml
name: van_escolar
version: 1.0.0+1  # versionName + versionCode
minSdk: 21        # Android 5.0+
targetSdk: 34     # Android 14
compileSdk: 34
```

---

## 🏗️ Pipeline de Build

```
┌─────────────────────────────────────────────────────────────────┐
│                    Flutter Build Pipeline                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. Setup do Ambiente                                           │
│     └─→ Flutter SDK 3.x + Android SDK + Java 17                │
│                                                                 │
│  2. Configuração                                                 │
│     └─→ API_BASE_URL + Firebase + Signing                      │
│                                                                 │
│  3. Build                                                       │
│     ├─→ Debug (desenvolvimento)                                │
│     ├─→ APK Release (distribuição direta)                      │
│     └─→ AAB (Google Play Store)                                │
│                                                                 │
│  4. Assinatura                                                  │
│     └─→ Keystore de produção                                   │
│                                                                 │
│  5. Distribuição                                                │
│     ├─→ Google Play Console                                    │
│     ├─→ Firebase App Distribution                              │
│     └─→ Download direto (APK)                                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
mobile/van_escolar/
├── .qwen/
│   └── agents/
│       └── flutter-build-agent.md    # Este arquivo
├── android/
│   ├── app/
│   │   ├── build.gradle.kts          # Config de build Android
│   │   ├── src/
│   │   │   └── main/
│   │   │       ├── AndroidManifest.xml
│   │   │       ├── kotlin/
│   │   │       └── res/
│   │   └── google-services.json      # Firebase config
│   ├── build.gradle.kts              # Build project-level
│   ├── gradle.properties             # Propriedades Gradle
│   ├── gradlew / gradlew.bat         # Gradle wrapper
│   └── key.properties                # Signing config (não versionar)
├── lib/
│   ├── main.dart                     # Entry point
│   ├── config/
│   │   └── api_config.dart           # Configuração da API
│   ├── services/
│   │   └── firebase_service.dart     # Firebase integration
│   └── ...
├── scripts/
│   ├── build-apk.sh                  # Script de build APK
│   ├── build-aab.sh                  # Script de build AAB
│   └── deploy-play-store.sh          # Deploy automatizado
├── .flutter-plugins-dependencies
├── pubspec.yaml                      # Dependências Flutter
└── README.md
```

---

## 🚀 Passo a Passo do Build

### Fase 1: Preparação do Ambiente

#### 1.1. Instalar Flutter SDK
```bash
# Windows (PowerShell como Admin)
winget install Flutter.Flutter

# Ou baixar manualmente:
# https://docs.flutter.dev/get-started/install/windows

# Verificar instalação
flutter --version
flutter doctor
```

#### 1.2. Instalar Android Studio
```bash
# Windows
winget install Google.AndroidStudio

# Configurar após instalação:
# 1. Tools → SDK Manager
# 2. Instalar:
#    - Android SDK Platform 34
#    - Android SDK Build-Tools 34
#    - Android Emulator (opcional)
#    - Android SDK Command-line Tools
```

#### 1.3. Configurar Variáveis de Ambiente
```powershell
# PowerShell - Adicionar ao PATH
$env:Path += ";C:\src\flutter\bin"
$env:Path += ";C:\Users\Usuario\AppData\Local\Android\Sdk\platform-tools"
$env:Path += ";C:\Users\Usuario\AppData\Local\Android\Sdk\cmdline-tools\latest\bin"

# Definir ANDROID_HOME
[Environment]::SetEnvironmentVariable("ANDROID_HOME", "C:\Users\Usuario\AppData\Local\Android\Sdk", "User")
[Environment]::SetEnvironmentVariable("JAVA_HOME", "C:\Program Files\Android\Android Studio\jbr", "User")
```

#### 1.4. Aceitar Licenças Android
```bash
flutter doctor --android-licenses
# Aceite todas as licenças (y)
```

#### 1.5. Verificar Configuração
```bash
flutter doctor -v

# Saída esperada (todos os checks verdes):
# ✓ Flutter version
# ✓ Android toolchain
# ✓ Chrome - develop for the web
# ✓ Visual Studio - develop for Windows
# ✓ Android Studio
# ✓ Connected device
```

---

### Fase 2: Configurar Keystore de Assinatura

#### 2.1. Gerar Keystore (Primeira Vez)
```bash
# Navegar até o diretório android
cd mobile\van_escolar\android

# Gerar keystore
keytool -genkey -v -keystore van-escolar-upload-key.keystore -alias van-escolar -keyalg RSA -keysize 2048 -validity 10000

# Informações solicitadas:
# - Nome e sobrenome: Van Escolar Team
# - Nome da organização: Van Escolar
# - Cidade: São Paulo
# - Estado: SP
# - Código do país: BR

# Senha: Use uma senha forte e guarde em local seguro!
```

#### 2.2. Configurar key.properties
Criar arquivo `android/key.properties`:
```properties
storePassword=<senha-da-keystore>
keyPassword=<senha-da-chave>
keyAlias=van-escolar
storeFile=../van-escolar-upload-key.keystore
```

**⚠️ IMPORTANTE:** Adicionar `key.properties` e `*.keystore` ao `.gitignore`

#### 2.3. Atualizar build.gradle.kts
```kotlin
// android/app/build.gradle.kts

// Adicionar no topo
val keystorePropertiesFile = rootProject.file("key.properties")
val keystoreProperties = java.util.Properties()
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(java.io.FileInputStream(keystorePropertiesFile))
}

android {
    // ... configurações existentes
    
    signingConfigs {
        create("release") {
            keyAlias = keystoreProperties["keyAlias"] as String
            keyPassword = keystoreProperties["keyPassword"] as String
            storeFile = file(keystoreProperties["storeFile"] as String)
            storePassword = keystoreProperties["storePassword"] as String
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

---

### Fase 3: Configurar API Base URL

#### 3.1. Para Desenvolvimento
```bash
# Emulator Android (localhost do PC)
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8080

# Emulator iOS (localhost do PC)
flutter run --dart-define=API_BASE_URL=http://localhost:8080

# Dispositivo físico (rede local)
# Substitua SEU_IP pelo IP do seu computador
flutter run --dart-define=API_BASE_URL=http://192.168.1.XXX:8080
```

#### 3.2. Para Produção (OCI Deployed)
```bash
# Substitua SEU_IP_OCI pelo IP público da instância OCI
flutter run --dart-define=API_BASE_URL=http://SEU_IP_OCI:8080

# Ou com domínio e HTTPS (recomendado)
flutter run --dart-define=API_BASE_URL=https://api.vanescolar.com.br
```

---

### Fase 4: Builds

#### 4.1. Build de Debug (Desenvolvimento)
```bash
cd mobile\van_escolar

# Build APK debug
flutter build apk --debug

# Output: build/app/outputs/flutter-apk/app-debug.apk

# Rodar em dispositivo conectado
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8080
```

#### 4.2. Build APK Release (Distribuição Direta)
```bash
cd mobile\van_escolar

# Build APK release
flutter build apk --release \
  --dart-define=API_BASE_URL=https://api.vanescolar.com.br \
  --build-name=1.0.0 \
  --build-number=1

# Output: build/app/outputs/flutter-apk/release/app-release.apk

# Tamanho aproximado: 40-60 MB
```

#### 4.3. Build AAB (Google Play Store)
```bash
cd mobile\van_escolar

# Build AAB release
flutter build appbundle --release \
  --dart-define=API_BASE_URL=https://api.vanescolar.com.br \
  --build-name=1.0.0 \
  --build-number=1

# Output: build/app/outputs/bundle/release/app-release.aab

# Upload para Google Play Console
```

#### 4.4. Build Split por ABI (Opcional - APKs menores)
```bash
flutter build apk --split-per-abi --release

# Output:
# - app-armeabi-v7a-release.apk  (~20MB - dispositivos 32-bit)
# - app-arm64-v8a-release.apk    (~25MB - dispositivos 64-bit)
# - app-x86_64-release.apk       (~25MB - emulators)
```

---

### Fase 5: Testar o Build

#### 5.1. Instalar APK em Dispositivo
```bash
# Listar dispositivos conectados
flutter devices

# Instalar APK
flutter install --apk-path=build/app/outputs/flutter-apk/release/app-release.apk

# Ou via ADB
adb install build/app/outputs/flutter-apk/release/app-release.apk
```

#### 5.2. Testar Funcionalidades
```
✓ Login/Registro
✓ Notificações push
✓ Sincronização com API
✓ Armazenamento local
✓ Navegação entre telas
✓ Permissões Android
```

---

## 📤 Distribuição

### Opção A: Google Play Store

#### 5.1. Preparar para Publicação
```bash
# Gerar AAB assinado
flutter build appbundle --release \
  --dart-define=API_BASE_URL=https://api.vanescolar.com.br

# Verificar AAB
bundletool build-apks --bundle=build/app/outputs/bundle/release/app-release.aab \
  --output=/tmp/app.apks \
  --mode=universal
```

#### 5.2. Google Play Console
1. Acesse: https://play.google.com/console
2. Criar aplicativo
3. Preencher informações:
   - **Nome:** Van Escolar
   - **Categoria:** Educação / Transporte
   - **Classificação:** Livre
4. Upload do AAB em: Produção → Criar nova release
5. Preencher ficha da loja (descrição, screenshots)
6. Enviar para revisão

#### 5.3. Configurar Google Play App Signing
```
1. Play Console → Setup → App integrity
2. Opt-in para Play App Signing
3. Upload da chave de upload (upload-key.keystore)
```

---

### Opção B: Firebase App Distribution

#### 5.4. Configurar Firebase Distribution
```bash
# Adicionar ao pubspec.yaml
dependencies:
  firebase_app_distribution: ^0.2.0

# Instalar Firebase CLI
npm install -g firebase-tools

# Login
firebase login

# Configurar projeto
firebase init appdistribution
```

#### 5.5. Distribuir via Firebase
```bash
# Distribuir APK
firebase appdistribution:distribute build/app/outputs/flutter-apk/release/app-release.apk \
  --app 1:123456789:android:abcdef123456 \
  --groups testers \
  --release-notes "Versão 1.0.0 - Lançamento inicial"

# Distribuir AAB
firebase appdistribution:distribute build/app/outputs/bundle/release/app-release.aab \
  --app 1:123456789:android:abcdef123456 \
  --groups testers
```

---

### Opção C: Download Direto (APK)

#### 5.6. Hospedar APK
```bash
# Opções de hospedagem:
# 1. GitHub Releases
# 2. Firebase Hosting
# 3. AWS S3
# 4. Site próprio

# Exemplo: GitHub Releases
gh release create v1.0.0 \
  build/app/outputs/flutter-apk/release/app-release.apk \
  --title "Van Escolar v1.0.0" \
  --notes "Lançamento inicial da aplicação"
```

---

## 🔄 CI/CD Automatizado

### GitHub Actions (.github/workflows/flutter-build.yml)
```yaml
name: Flutter Build & Deploy

on:
  push:
    tags:
      - 'v*'
  pull_request:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Java
        uses: actions/setup-java@v4
        with:
          java-version: '17'
          distribution: 'temurin'
      
      - name: Setup Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.x'
          channel: 'stable'
          cache: true
      
      - name: Get dependencies
        run: flutter pub get
        working-directory: mobile/van_escolar
      
      - name: Run tests
        run: flutter test
        working-directory: mobile/van_escolar
      
      - name: Build APK Release
        run: |
          flutter build apk --release \
            --dart-define=API_BASE_URL=${{ secrets.API_BASE_URL }} \
            --build-name=${{ github.ref_name }} \
            --build-number=${{ github.run_number }}
        working-directory: mobile/van_escolar
      
      - name: Build AAB Release
        run: |
          flutter build appbundle --release \
            --dart-define=API_BASE_URL=${{ secrets.API_BASE_URL }} \
            --build-name=${{ github.ref_name }} \
            --build-number=${{ github.run_number }}
        working-directory: mobile/van_escolar
      
      - name: Upload APK Artifact
        uses: actions/upload-artifact@v4
        with:
          name: app-release-apk
          path: mobile/van_escolar/build/app/outputs/flutter-apk/release/app-release.apk
      
      - name: Upload AAB Artifact
        uses: actions/upload-artifact@v4
        with:
          name: app-release-aab
          path: mobile/van_escolar/build/app/outputs/bundle/release/app-release.aab
      
      - name: Create GitHub Release
        if: startsWith(github.ref, 'refs/tags/v')
        uses: softprops/action-gh-release@v1
        with:
          files: |
            mobile/van_escolar/build/app/outputs/flutter-apk/release/app-release.apk
            mobile/van_escolar/build/app/outputs/bundle/release/app-release.aab
          generate_release_notes: true
      
      - name: Deploy to Firebase App Distribution
        if: startsWith(github.ref, 'refs/tags/v')
        run: |
          firebase appdistribution:distribute \
            mobile/van_escolar/build/app/outputs/flutter-apk/release/app-release.apk \
            --app ${{ secrets.FIREBASE_APP_ID }} \
            --groups testers \
            --release-notes "Release ${{ github.ref_name }}"
        env:
          FIREBASE_TOKEN: ${{ secrets.FIREBASE_TOKEN }}
      
      - name: Upload to Google Play
        if: startsWith(github.ref, 'refs/tags/v')
        uses: r0adkll/upload-google-play@v1
        with:
          serviceAccountJsonPlainText: ${{ secrets.GOOGLE_PLAY_SERVICE_ACCOUNT }}
          packageName: com.vanescolar.app
          releaseFiles: mobile/van_escolar/build/app/outputs/bundle/release/app-release.aab
          track: internal
          status: draft
```

---

## 🔧 Scripts de Build

### scripts/build-apk.sh
```bash
#!/bin/bash
# Build APK Release para Van Escolar

set -e

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}=== Van Escolar - Build APK ===${NC}"

# Verificar dependências
echo -e "${YELLOW}Verificando Flutter...${NC}"
flutter --version

echo -e "${YELLOW}Verificando dependências...${NC}"
cd mobile/van_escolar
flutter pub get

# API URL
API_URL="${API_BASE_URL:-https://api.vanescolar.com.br}"
echo -e "${YELLOW}API Base URL: ${API_URL}${NC}"

# Build
echo -e "${YELLOW}Iniciando build APK...${NC}"
flutter build apk --release \
  --dart-define=API_BASE_URL=${API_URL} \
  --build-name=1.0.0 \
  --build-number=1

# Output
APK_PATH="build/app/outputs/flutter-apk/release/app-release.apk"
APK_SIZE=$(du -h $APK_PATH | cut -f1)

echo -e "${GREEN}✓ Build concluído!${NC}"
echo -e "${GREEN}  Arquivo: ${APK_PATH}${NC}"
echo -e "${GREEN}  Tamanho: ${APK_SIZE}${NC}"

# Opcional: Instalar no dispositivo
if [ "$1" == "--install" ]; then
    echo -e "${YELLOW}Instalando no dispositivo...${NC}"
    flutter install --apk-path=$APK_PATH
fi
```

### scripts/build-aab.sh
```bash
#!/bin/bash
# Build AAB para Google Play Store

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${GREEN}=== Van Escolar - Build AAB ===${NC}"

cd mobile/van_escolar

API_URL="${API_BASE_URL:-https://api.vanescolar.com.br}"

echo -e "${YELLOW}API Base URL: ${API_URL}${NC}"
echo -e "${YELLOW}Iniciando build AAB...${NC}"

flutter build appbundle --release \
  --dart-define=API_BASE_URL=${API_URL} \
  --build-name=1.0.0 \
  --build-number=1

AAB_PATH="build/app/outputs/bundle/release/app-release.aab"
AAB_SIZE=$(du -h $AAB_PATH | cut -f1)

echo -e "${GREEN}✓ Build AAB concluído!${NC}"
echo -e "${GREEN}  Arquivo: ${AAB_PATH}${NC}"
echo -e "${GREEN}  Tamanho: ${AAB_SIZE}${NC}"
echo -e "${YELLOW}  Pronto para upload na Google Play Store${NC}"
```

---

## 🐛 Troubleshooting

### Problema: Build falha com erro de Gradle
```bash
# Limpar build
cd mobile/van_escolar
flutter clean
flutter pub get

# Rebuild
flutter build apk --release
```

### Problema: Erro de assinatura
```bash
# Verificar key.properties
cat android/key.properties

# Verificar keystore existe
ls -la android/*.keystore

# Regenerar keystore se necessário
keytool -genkey -v -keystore android/van-escolar-upload-key.keystore \
  -alias van-escolar -keyalg RSA -keysize 2048 -validity 10000
```

### Problema: API não conecta
```bash
# Verificar API_BASE_URL
# Emulator Android: http://10.0.2.2:8080
# Dispositivo físico: http://SEU_IP_LOCAL:8080
# Produção: https://api.vanescolar.com.br

# Testar conexão
curl http://SEU_IP:8080/health
```

### Problema: APK muito grande
```bash
# Build split por ABI
flutter build apk --split-per-abi --release

# Ou habilitar ProGuard/R8
# android/app/build.gradle.kts
buildTypes {
    release {
        isMinifyEnabled = true
        isShrinkResources = true
    }
}
```

---

## 📊 Tamanhos de Build

| Tipo | Tamanho | Uso |
|------|---------|-----|
| Debug APK | ~60 MB | Desenvolvimento |
| Release APK | ~40 MB | Distribuição direta |
| Release APK (split) | ~20-25 MB | Por arquitetura |
| AAB | ~35 MB | Google Play Store |

---

## ✅ Checklist de Release

```
□ Versão atualizada no pubspec.yaml
□ Changelog atualizado
□ API_BASE_URL configurada para produção
□ Keystore de produção configurada
□ Build APK testada em dispositivo físico
□ Build AAB validada com bundletool
□ Screenshots atualizadas (Play Store)
□ Firebase Distribution enviado
□ GitHub Release criado
□ Google Play Store upload (se aplicável)
```

---

## 📞 Suporte

- **Flutter Docs:** https://docs.flutter.dev/
- **Android Build:** https://developer.android.com/studio/build
- **Google Play:** https://support.google.com/googleplay/android-developer
- **Firebase Distribution:** https://firebase.google.com/docs/app-distribution

---

**Versão do Agente:** 1.0.0  
**Última Atualização:** 2026-03-02  
**Compatibilidade:** Flutter 3.x, Android SDK 34, Java 17, Gradle 8.x
