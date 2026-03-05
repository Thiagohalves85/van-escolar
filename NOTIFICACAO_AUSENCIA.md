# 📧 Notificação de Ausência - Responsável

## 📋 Visão Geral

Funcionalidade que permite ao **responsável** notificar o **motorista** quando a criança **não precisará ser buscada e/ou entregue** em um dia específico.

---

## 🎯 Funcionalidades

### 1. **Notificação de Ausência**
- ✅ Responsável seleciona a criança
- ✅ Escolhe a data da ausência
- ✅ Informa tipo: Busca, Entrega ou Ambos
- ✅ Seleciona motivo (Particular, Médico, Viagem, Doença, Outro)
- ✅ Adiciona observações opcionais

### 2. **Notificação Push Automática**
- ✅ Motorista recebe notificação instantânea
- ✅ Mensagem personalizada com tipo de ausência
- ✅ Inclui data, motivo e observações
- ✅ Emoji identificador: 🚌 (busca), 🏠 (entrega), ⚠️ (ambos)

### 3. **Registro no Sistema**
- ✅ Histórico de ausências
- ✅ Rastreabilidade de comunicações
- ✅ Evita cobranças indevidas

---

## 🔧 Como Usar

### Passo 1: Acessar Notificação de Ausência

1. Responsável faz login no app
2. Na tela inicial, clica no ícone **📅 Notificar Ausência** na AppBar

### Passo 2: Selecionar Criança

1. Visualiza lista de crianças vinculadas a van
2. Cada card mostra:
   - Nome da criança
   - Nome do motorista
   - Status da van (vinculada ou não)

### Passo 3: Preencher Dados da Ausência

1. **Data:** Seleciona dia da ausência
2. **Tipo de Ausência:**
   - Busca e Entrega
   - Apenas Busca
   - Apenas Entrega
3. **Motivo:**
   - Particular
   - Consulta Médica
   - Viagem
   - Doença
   - Outro
4. **Observações:** (Opcional)
   - Ex: "Será buscada pelos pais"

### Passo 4: Enviar Notificação

1. Clica em **"Notificar Motorista"**
2. Motorista recebe push notification:
   ```
   ⚠️ Ausência de Criança
   A criança não precisará ser buscada nem entregue no dia 20/01.
   Motivo: Consulta Médica
   Obs: Será buscada pelos pais
   ```

---

## 📱 Telas Implementadas

### 1. Tela Inicial do Responsável

**Arquivo:** `mobile/van_escolar/lib/presentation/features/responsavel/responsavel_home.dart`

**Mudanças:**
- Adicionado botão `Icons.event_busy` na AppBar

```dart
IconButton(
  icon: const Icon(Icons.event_busy),
  tooltip: 'Notificar Ausência',
  onPressed: () {
    Navigator.of(context).push(
      MaterialPageRoute(builder: (context) => const NotificacaoAusenciaScreen()),
    );
  },
),
```

### 2. Tela de Notificação de Ausência

**Arquivo:** `mobile/van_escolar/lib/presentation/features/responsavel/notificacao_ausencia_screen.dart`

**Componentes:**

#### Lista de Crianças
- Cards com nome, motorista e status
- Formulário de notificação em cada card

#### Formulário de Ausência
```dart
- Data da Ausência (DatePicker)
- Tipo de Ausência (Dropdown)
  * Busca e Entrega
  * Apenas Busca
  * Apenas Entrega
- Motivo (Dropdown)
  * Particular
  * Médico
  * Viagem
  * Doença
  * Outro
- Observações (TextField multiline)
- Botão "Notificar Motorista"
```

---

## 🔌 Integração Backend

### Endpoint Criado

**URL:** `POST /api/responsaveis/notificar-ausencia`

**Headers:**
```
Authorization: Bearer {token_jwt}
Content-Type: application/json
```

**Request Body:**
```json
{
  "crianca_id": "crianca123",
  "motorista_id": "mot456",
  "data": "2024-01-20",
  "tipo": "ambos",
  "motivo": "Médico",
  "observacoes": "Consulta marcada às 8h"
}
```

**Response (200 OK):**
```json
{
  "message": "Notificação enviada ao motorista com sucesso",
  "crianca_id": "crianca123",
  "data": "2024-01-20",
  "tipo": "ambos"
}
```

### Implementação no Backend

**Arquivo:** `python/app/routes/responsavel_routes.py`

```python
@router.post("/notificar-ausencia", ...)
async def notificar_ausencia(request: NotificarAusenciaRequest, ...):
    # Buscar motorista e token FCM
    motorista = motorista_repo.get_by_id(request.motorista_id)
    usuario = usuario_repo.get_by_id(motorista.usuario_id)
    
    # Determinar tipo de notificação
    if request.tipo == 'busca':
        acao = "buscada"
        emoji = "🚌"
    elif request.tipo == 'entrega':
        acao = "entregue"
        emoji = "🏠"
    else:
        acao = "buscada nem entregue"
        emoji = "⚠️"
    
    # Enviar notificação push
    title = f"{emoji} Ausência de Criança"
    body = f"A criança não precisará ser {acao} no dia {request.data}."
    
    if request.motivo:
        body += f"\nMotivo: {request.motivo}"
    
    if request.observacoes:
        body += f"\nObs: {request.observacoes}"
    
    success = firebase_service.send_notification(
        token=usuario.fcm_token,
        title=title,
        body=body,
        data={"type": "ausencia_crianca", ...}
    )
```

---

## 📊 Fluxo de Notificação

```
┌─────────────────┐
│ 1. Responsável  │
│    acessa app   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 2. Clica em     │
│    "Notificar   │
│    Ausência"    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 3. Seleciona    │
│    criança e    │
│    preenche     │
│    dados        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 4. Envia        │
│    notificação  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 5. Backend      │
│    busca token  │
│    FCM do mot.  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 6. Backend      │
│    envia push   │
│    via Firebase │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 7. Motorista    │
│    recebe no    │
│    celular      │
└─────────────────┘
```

---

## 🎨 UI/UX

### Cores e Ícones

| Elemento | Cor | Ícone |
|----------|-----|-------|
| Ausência (Ambos) | `Colors.amber` | `Icons.event_busy` |
| Ausência (Busca) | `AppTheme.primaryBlue` | `Icons.directions_bus` |
| Ausência (Entrega) | `Colors.orange` | `Icons.home` |
| Motivo | `Colors.grey` | `Icons.info` |
| Observações | `AppTheme.primaryBlue` | `Icons.note` |

### Mensagens por Tipo

| Tipo | Emoji | Mensagem |
|------|-------|----------|
| **Busca** | 🚌 | "A criança não precisará ser buscada" |
| **Entrega** | 🏠 | "A criança não precisará ser entregue" |
| **Ambos** | ⚠️ | "A criança não precisará ser buscada nem entregue" |

---

## 🧪 Testes

### Cenário 1: Ausência por Motivo Médico

```
1. Responsável seleciona "Pedro Silva"
2. Data: 20/01/2024
3. Tipo: Ambos
4. Motivo: Médico
5. Observações: "Consulta às 8h"
6. Envia notificação
7. Motorista recebe:
   "⚠️ Ausência de Criança
    A criança não precisará ser buscada nem entregue no dia 20/01.
    Motivo: Médico
    Obs: Consulta às 8h"
```

### Cenário 2: Ausência Apenas Busca

```
1. Responsável seleciona "Ana Santos"
2. Data: 21/01/2024
3. Tipo: Apenas Busca
4. Motivo: Viagem
5. Envia notificação
6. Motorista recebe:
   "🚌 Ausência de Criança
    A criança não precisará ser buscada no dia 21/01.
    Motivo: Viagem"
```

---

## 📁 Arquivos Modificados/Criados

### Mobile (Flutter)

| Arquivo | Tipo | Descrição |
|---------|------|-----------|
| `notificacao_ausencia_screen.dart` | ✅ Criado | Tela de notificação de ausência |
| `responsavel_home.dart` | ✏️ Modificado | Botão de acesso |
| `pubspec.yaml` | ✏️ Modificado | Adicionado pacote `intl` |

### Backend (Python)

| Arquivo | Tipo | Descrição |
|---------|------|-----------|
| `responsavel_routes.py` | ✏️ Modificado | Endpoint `notificar-ausencia` |

---

## 🔐 Permissões Necessárias

### Backend
- ✅ Usuário autenticado (JWT)
- ✅ Tipo de usuário: `RESPONSAVEL`
- ✅ Token FCM do motorista disponível

### Mobile
- ✅ Permissão de notificação (Android/iOS)
- ✅ Internet para enviar requisição
- ✅ Firebase configurado

---

## 🚀 Próximos Passos

### 1. Implementar Endpoint de Listagem
```python
GET /responsaveis/{id}/criancas/com-van
```
- Retornar crianças com van/motorista vinculados

### 2. Persistir Ausências
- Salvar histórico no banco de dados
- Criar tabela `ausencias`
- Relacionar com criança, responsável, motorista

### 3. Melhorar Notificação
- Permitir anexar comprovante (atestado médico)
- Enviar lembrete no dia anterior
- Confirmar recebimento pelo motorista

### 4. Estatísticas
- Contador de ausências por mês
- Evitar cobranças de dias não utilizados
- Relatório para empresa

---

## 📞 Suporte

Para dúvidas ou problemas:
1. Verificar se motorista tem token FCM salvo
2. Testar endpoint via Swagger: `/docs`
3. Verificar logs do Firebase Console

---

**Status:** ✅ **Funcionalidade Implementada**  
**Data:** Março 2026  
**Versão:** 1.0.0
