# Van Escolar - Mobile App (Flutter)

Este é o aplicativo móvel oficial para o projeto **Van Escolar**. Ele foi desenhado para atender 3 perfis diferentes: **Empresas**, **Responsáveis** e **Motoristas**, provendo uma interface limpa, moderna (Material Design 3) e fácil de usar.

O projeto segue os princípios de **Clean Architecture**, gerenciamento reativo de estado com **Riverpod**, navegação com **GoRouter** e **Firebase** para a Autenticação (Login/Cadastro).

---

## 🚀 Como Executar o Projeto Localmente

Para rodar o projeto do zero, você precisará levantar a API Backend em Go e, em seguida, executar o App Flutter em um emulador Android.

### 1. Preparando e Executando o Backend (API Go)

O aplicativo móvel consome uma API REST. O backend deve estar em execução na sua máquina local antes de fazermos as requisições pelo emulador.

1. Abra um terminal na pasta raiz do seu backend Go (presumivelmente `C:\Users\Usuario\Documents\projetos\go\van-escolar\backend` ou similar).
2. Configure as variáveis de ambiente necessárias (como a string de conexão do Banco de Dados PostgreSQL/SQLite e os secrets do JWT).
3. Inicie o servidor:
   ```bash
   go run main.go
   # O servidor geralmente iniciará na porta 8080 (http://localhost:8080)
   ```

> **Aviso de Rede para Emuladores Android:**  
> O emulador do Android não acessa o `localhost` da sua máquina através de `http://localhost:8080`. Em vez disso, o Android usa um IP de alias especial: **`http://10.0.2.2:8080`**.  
> O arquivo `lib/core/network/api_client.dart` já está preconfigurado para apontar para `http://10.0.2.2:8080/api` por padrão.

---

### 2. Configurando o Firebase no App Mobile

O aplicativo depende do Firebase Authentication. Você precisa fornecer o arquivo de configuração para conectar seu app Android ao seu projeto Firebase na nuvem.

1. Vá até o [Console do Firebase](https://console.firebase.google.com/).
2. Crie um novo projeto (ex: *Van Escolar*) e ative a funcionalidade **Authentication** (E-mail e Senha).
3. Registre um aplicativo Android no console do Firebase. Ele pedirá o pacote (Package Name), que está em `android/app/build.gradle` (ex: `com.example.van_escolar`).
4. Baixe o arquivo `google-services.json`.
5. Coloque o arquivo baixado exatamente na pasta:
   ```
   android/app/google-services.json
   ```
6. *(Garantia)* O `pubspec.yaml` já possui o pacote `firebase_core`. O projeto está pronto para reconhecer as credenciais que você acabou de adicionar.

---

### 3. Rodando o App no Emulador Android

Com o backend rodando e o Firebase configurado, hora de iniciar o App:

1. **Abra o emulador Android** pelo **Android Studio** (Virtual Device Manager) ou conecte seu celular via cabo habilitando o modo de depuração USB.
2. Abra o terminal raiz do projeto mobile: 
   ```bash
   cd C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar
   ```
3. Instale as dependências com o pubspec:
   ```bash
   flutter pub get
   ```
4. Execute o aplicativo:
   ```bash
   flutter run
   ```
5. Você poderá escolher o emulador na lista se houver mais de um dispositivo conectado.

---

## 🏗 Estrutura do Projeto (Clean Architecture)

- **`lib/core/`**: Temas (Cores e Fontes), Client de API (Dio) e Singleton do Secure Storage/Firebase.
- **`lib/domain/`**: Entidades Base (User, Motorista, Van), Repositórios Abstratos e Casos de Uso.
- **`lib/data/`**: Modelos (DTOs Json), implementação concreta dos Repositórios e chamadas às APIs do backend.
- **`lib/application/`**: Sistema de Rotas Globais com `go_router` e Provedores do `Riverpod` centralizando o Estado de Autenticação.
- **`lib/presentation/`**: Interfaces de usuário desenhadas separando os fluxos por **Perfil** (Auth, Empresa, Motorista, Responsável).

---

## 🛠 Resolvendo Problemas Comuns

- **"Erro ao conectar com a API (SocketException)"**: Verifique se o seu backend na porta 8080 está ligado e não travou. Certifique-se também de que o arquivo `api_client.dart` está apontando para o IP que resolve a host machine (`10.0.2.2` no emulador ou seu IP de rede local `192.168.x.x` caso use um dispositivo real físico).
- **"Erro no processo App:MissingPluginException / Firebase"**: Se esqueceu de colocar o `google-services.json`, ele dará erro no Android. Adicione e refaça a build do zero parando o processo (Stop) e rodando `flutter clean && flutter run`.
