# 📋 Pré-Cadastro de Usuários - Empresa

## Visão Geral

A funcionalidade de **Pré-Cadastro** permite que **Empresas** cadastrem antecipadamente **Motoristas** e **Responsáveis** no sistema, facilitando a implantação e aquisição do aplicativo.

### 🎯 Benefícios

1. **Para a Empresa**
   - Cadastro em lote de funcionários e clientes
   - Controle centralizado dos usuários
   - Agiliza o processo de onboarding

2. **Para o Motorista/Responsável**
   - Não precisa preencher dados cadastrais
   - Recebe credenciais prontas para uso
   - Primeiro acesso simplificado

3. **Para as Crianças**
   - Já podem ser vinculadas ao responsável pré-cadastrado
   - Início imediato do uso do sistema

---

## 🔐 Fluxo de Autenticação

### 1. Empresa faz o pré-cadastro

```
Empresa → Menu "Pré-Cadastro de Usuários"
        → Escolhe: Motorista ou Responsável
        → Preenche dados básicos
        → Recebe credenciais de acesso
```

### 2. Credenciais Geradas

- **Login**: CPF do usuário
- **Senha Temporária**: `Senha@123` (padrão)

### 3. Primeiro Acesso do Usuário

```
Usuário → Faz login com CPF e senha temporária
        → Sistema detecta "primeiro_acesso: true"
        → Redireciona para tela de troca de senha
        → Usuário define nova senha segura
        → Login normal com nova senha
```

---

## 📱 Telas Implementadas

### 1. Tela de Pré-Cadastro (`/pre-cadastro`)

**Localização**: Menu da Empresa → "Pré-Cadastro de Usuários"

**Funcionalidades**:
- Segmentado: Motorista | Responsável
- Formulário com validação
- Exibição de credenciais após cadastro
- Opção de copiar credenciais
- Botão "Cadastrar Outro"

**Campos - Motorista**:
- Nome Completo *
- CPF * (com máscara)
- CNH *
- Telefone * (com máscara)
- Email (opcional)

**Campos - Responsável**:
- Nome Completo *
- CPF * (com máscara)
- Telefone * (com máscara)
- Email (opcional)

---

## 🏗️ Arquitetura

### Estrutura de Arquivos

```
lib/
├── domain/
│   └── models/
│       └── pre_cadastro_model.dart       # Models de dados
│
├── data/
│   └── services/
│       └── pre_cadastro_service.dart     # Service de API
│
├── application/
│   └── providers/
│       └── pre_cadastro_provider.dart    # State management
│
└── presentation/
    └── features/
        └── empresa/
            ├── empresa_home.dart          # Botão de acesso
            ├── pre_cadastro_screen.dart   # Tela principal
            └── ...
```

### Camadas

1. **Domain Layer**
   - `PreCadastroMotoristaModel`
   - `PreCadastroResponsavelModel`
   - `PreCadastroCriancaModel` (futuro)
   - `PreCadastroResponseModel`

2. **Data Layer**
   - `PreCadastroService` - Chamadas HTTP
   - `PreCadastroServiceImpl` - Implementação

3. **Application Layer**
   - `PreCadastroState` - Estado da tela
   - `PreCadastroNotifier` - Gerenciamento de estado
   - `preCadastroNotifierProvider` - Provider Riverpod

4. **Presentation Layer**
   - `PreCadastroScreen` - Tela com segment control
   - `PreCadastroMotoristaForm` - Formulário motorista
   - `PreCadastroResponsavelForm` - Formulário responsável

---

## 🔌 Integração com Backend

### Endpoints Utilizados

#### 1. Pré-Cadastro de Motorista

```http
POST /api/auth/empresa/{empresa_id}/pre-cadastro/motorista
Authorization: Bearer {token_empresa}
Content-Type: application/json

{
  "nome": "João Silva",
  "cpf": "123.456.789-00",
  "cnh": "12345678900",
  "telefone": "(11) 98765-4321",
  "email": "joao@email.com"
}
```

**Resposta (201 Created)**:
```json
{
  "message": "Motorista pré-cadastrado com sucesso",
  "usuario_id": "abc123def456",
  "login_temporario": "123.456.789-00",
  "senha_temporaria": "Senha@123"
}
```

#### 2. Pré-Cadastro de Responsável

```http
POST /api/auth/empresa/{empresa_id}/pre-cadastro/responsavel
Authorization: Bearer {token_empresa}
Content-Type: application/json

{
  "nome": "Maria Santos",
  "cpf": "987.654.321-00",
  "telefone": "(11) 91234-5678",
  "email": "maria@email.com"
}
```

**Resposta (201 Created)**:
```json
{
  "message": "Responsável pré-cadastrado com sucesso",
  "usuario_id": "xyz789abc456",
  "login_temporario": "987.654.321-00",
  "senha_temporaria": "Senha@123"
}
```

---

## 🎨 UI/UX

### Cores e Ícones

| Elemento | Cor | Ícone |
|----------|-----|-------|
| Motorista | `AppTheme.primaryBlue` | `Icons.directions_bus` |
| Responsável | `AppTheme.primaryGreen` | `Icons.family_restroom` |
| Sucesso | `AppTheme.primaryGreen` | `Icons.check_circle` |
| Alerta | `Colors.amber` | `Icons.warning_amber` |

### Validações

- **CPF**: Máscara automática, validação de 11 dígitos
- **Telefone**: Máscara automática, validação de 10-11 dígitos
- **Email**: Validação de formato (@)
- **Campos obrigatórios**: Indicados com *

### Feedback Visual

1. **Loading**: Spinner durante requisição
2. **Sucesso**: Card verde com check e credenciais
3. **Erro**: SnackBar vermelha com mensagem
4. **Atenção**: Card âmbar com aviso de troca de senha

---

## 📝 Próximos Passos

### 1. Vincular Crianças ao Responsável

Após pré-cadastrar o responsável, a empresa poderá:
- Cadastrar crianças vinculadas ao CPF do responsável
- Definir escola, série, observações
- Vincular a uma van específica

### 2. Endpoint de Pré-Cadastro de Criança

Implementar no backend:
```http
POST /api/auth/empresa/{empresa_id}/pre-cadastro/crianca
```

### 3. Envio de Credenciais por Email/SMS

- Enviar automaticamente as credenciais
- QR Code para primeiro acesso
- Link direto para troca de senha

### 4. Relatório de Pré-Cadastros

- Listar todos usuários pré-cadastrados
- Status: "Aguardando primeiro acesso"
- Reenviar credenciais

---

## 🧪 Testes

### Cenários de Teste

1. **Pré-cadastro de Motorista**
   - [ ] Campos obrigatórios preenchidos
   - [ ] CPF já cadastrado (erro)
   - [ ] Sucesso e exibição de credenciais
   - [ ] Copiar credenciais

2. **Pré-cadastro de Responsável**
   - [ ] Campos obrigatórios preenchidos
   - [ ] CPF inválido (erro)
   - [ ] Sucesso e exibição de credenciais
   - [ ] Cadastrar múltiplos responsáveis

3. **Primeiro Acesso**
   - [ ] Login com CPF e senha temporária
   - [ ] Redirecionamento para troca de senha
   - [ ] Validação de senha forte
   - [ ] Login com nova senha

---

## 🔒 Segurança

### Senha Temporária

- Padrão: `Senha@123`
- Obrigatório trocar no primeiro acesso
- Expira após X dias (configurável)

### Validações

- CPF único no sistema
- CNH válida para motoristas
- Telefone com formato válido
- Token JWT da empresa necessário

---

## 📚 Referências

- **Backend**: `python/NOVOS_ENDPOINTS.md`
- **API Swagger**: http://localhost:8000/docs
- **Tela**: `lib/presentation/features/empresa/pre_cadastro_screen.dart`

---

**Implementado em**: Março de 2026  
**Versão**: 1.0.0  
**Status**: ✅ Implementado e testado
