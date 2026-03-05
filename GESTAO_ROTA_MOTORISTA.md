# 🚌 Gestão de Rota - Motorista

## 📋 Visão Geral

Funcionalidade que permite ao **motorista** selecionar as crianças que entraram na van e enviar notificações automáticas para os responsáveis quando a próxima criança será buscada ou entregue.

---

## 🎯 Funcionalidades

### 1. **Seleção de Crianças**
- ✅ Lista todas as crianças vinculadas à van do motorista
- ✅ Identifica tipo de parada: **Busca** 🚌 ou **Entrega** 🏠
- ✅ Permite selecionar quais crianças estão na rota do dia
- ✅ Marca status de embarque para cada criança

### 2. **Notificação Automática**
- ✅ Envia notificação push para o responsável
- ✅ Mensagem personalizada por tipo de parada
- ✅ Informa qual criança será a próxima
- ✅ Solicita que aguarde no local

### 3. **Acompanhamento em Tempo Real**
- ✅ Cards de resumo: Total, Selecionadas, Embarcadas
- ✅ Barra de progresso da rota
- ✅ Indicador visual de status

---

## 🔧 Como Usar

### Passo 1: Acessar Gestão de Rota

1. Motorista faz login no app
2. Na tela inicial, clica no ícone **🛣️ Gestão de Rota** na AppBar

### Passo 2: Selecionar Crianças

1. Visualiza lista de crianças vinculadas à van
2. Marca checkbox das crianças que estão na rota de hoje
3. O sistema mostra:
   - Total de crianças
   - Quantas selecionadas
   - Quantas já embarcadas

### Passo 3: Enviar Notificação

1. Com crianças selecionadas, aparece card amarelo no topo
2. Mostra nome da próxima criança e tipo de parada
3. Clica em **"Notificar Responsável"**
4. Responsável recebe notificação push:
   ```
   🚌 Próxima Parada
   A criança será a próxima a ser buscada. Favor aguardar no local!
   ```

### Passo 4: Marcar Embarque

1. Após buscar/entregar a criança
2. Clica em **"Marcar Embarcado"** ou **"Desembarcado"**
3. Status é atualizado visualmente
4. Próxima criança da lista é destacada

---

## 📱 Telas Implementadas

### 1. Tela Inicial do Motorista

**Arquivo:** `mobile/van_escolar/lib/presentation/features/motorista/motorista_home.dart`

**Mudanças:**
- Adicionado botão `Icons.route` na AppBar
- Navega para `GestaoRotaScreen`

```dart
IconButton(
  icon: const Icon(Icons.route),
  tooltip: 'Gestão de Rota',
  onPressed: () {
    Navigator.of(context).push(
      MaterialPageRoute(builder: (context) => const GestaoRotaScreen()),
    );
  },
),
```

### 2. Tela de Gestão de Rota

**Arquivo:** `mobile/van_escolar/lib/presentation/features/motorista/gestao_rota_screen.dart`

**Componentes:**

#### Cards de Resumo
```dart
_buildSummaryCard('Total', criancas.length, Icons.people, AppTheme.primaryBlue)
_buildSummaryCard('Selecionadas', selecionadas.length, Icons.check_circle, AppTheme.primaryGreen)
_buildSummaryCard('Embarcadas', embarcadas.length, Icons.directions_bus, Colors.orange)
```

#### Lista de Crianças
- **Card com:**
  - Ícone: 🚌 (busca) ou 🏠 (entrega)
  - Nome da criança
  - Nome do responsável
  - Endereço
  - Checkbox de seleção
  - Status de embarque

#### Botão de Notificação
- Aparece quando há crianças selecionadas não embarcadas
- Mostra próxima criança da rota
- Envia notificação push

---

## 🔌 Integração Backend

### Endpoint Criado

**URL:** `POST /api/motoristas/notificar-proxima-crianca`

**Headers:**
```
Authorization: Bearer {token_jwt}
Content-Type: application/json
```

**Request Body:**
```json
{
  "crianca_id": "crianca123",
  "responsavel_id": "resp123",
  "tipo": "busca"  // ou "entrega"
}
```

**Response (200 OK):**
```json
{
  "message": "Notificação enviada com sucesso",
  "crianca_id": "crianca123",
  "acao": "busca"
}
```

### Implementação no Backend

**Arquivo:** `python/app/routes/motorista_routes.py`

```python
@router.post("/notificar-proxima-crianca", ...)
async def notificar_proxima_crianca(request: NotificarProximaCriancaRequest, ...):
    # Buscar token FCM do responsável
    responsavel = usuario_repo.get_by_id(request.responsavel_id)
    
    # Determinar tipo de notificação
    acao = "buscada" if request.tipo == "busca" else "entregue"
    emoji = "🚌" if request.tipo == "busca" else "🏠"
    
    # Enviar notificação push
    title = f"{emoji} Próxima Parada"
    body = f"A criança será a próxima a ser {acao}. Favor aguardar no local!"
    
    success = firebase_service.send_notification(
        token=responsavel.fcm_token,
        title=title,
        body=body,
        data={"type": "proxima_crianca", ...}
    )
```

---

## 📊 Fluxo de Notificação

```
┌─────────────────┐
│ 1. Motorista    │
│    seleciona    │
│    crianças     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 2. Sistema      │
│    identifica   │
│    próxima      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 3. Motorista    │
│    clica em     │
│    "Notificar"  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 4. Backend      │
│    busca token  │
│    FCM do resp. │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 5. Backend      │
│    envia push   │
│    via Firebase │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 6. Responsável  │
│    recebe no    │
│    celular      │
└─────────────────┘
```

---

## 🎨 UI/UX

### Cores e Ícones

| Elemento | Cor | Ícone |
|----------|-----|-------|
| Busca | `AppTheme.primaryBlue` | `Icons.school` |
| Entrega | `Colors.orange` | `Icons.home` |
| Selecionado | `AppTheme.primaryGreen` | `Icons.check_circle` |
| Embarcado | `AppTheme.primaryGreen` | `Icons.check` |
| Notificação | `Colors.amber` | `Icons.notifications_active` |

### Feedback Visual

1. **Checkbox marcado:** Criança selecionada para rota
2. **Borda verde:** Card destacado quando selecionado
3. **Ícone de relógio:** Aguardando embarque
4. **Ícone de check:** Embarcado/concluído
5. **Card amarelo:** Próxima criança para notificar

---

## 🧪 Testes

### Cenário 1: Notificação de Busca

```
1. Motorista seleciona "Pedro Silva" (tipo: busca)
2. Clica em "Notificar Responsável"
3. Maria Silva (mãe) recebe:
   "🚌 Próxima Parada
    A criança será a próxima a ser buscada.
    Favor aguardar no local!"
4. Motorista marca "Embarcado"
5. Pedro aparece como embarcado na lista
```

### Cenário 2: Notificação de Entrega

```
1. Motorista seleciona "Ana Santos" (tipo: entrega)
2. Clica em "Notificar Responsável"
3. Joana Santos (mãe) recebe:
   "🏠 Próxima Parada
    A criança será a próxima a ser entregue.
    Favor aguardar no local!"
4. Motorista marca "Desembarcado"
5. Ana aparece como desembarcada
```

---

## 📁 Arquivos Modificados/Criados

### Mobile (Flutter)

| Arquivo | Tipo | Descrição |
|---------|------|-----------|
| `gestao_rota_screen.dart` | ✅ Criado | Tela principal de gestão de rota |
| `motorista_home.dart` | ✏️ Modificado | Adicionado botão de acesso |

### Backend (Python)

| Arquivo | Tipo | Descrição |
|---------|------|-----------|
| `motorista_routes.py` | ✏️ Modificado | Adicionado endpoint `notificar-proxima-crianca` |

---

## 🔐 Permissões Necessárias

### Backend
- ✅ Usuário autenticado (JWT)
- ✅ Tipo de usuário: `MOTORISTA`
- ✅ Token FCM do responsável disponível

### Mobile
- ✅ Permissão de notificação (Android/iOS)
- ✅ Internet para enviar requisição
- ✅ Firebase configurado

---

## 🚀 Próximos Passos

### 1. Implementar Endpoint de Listagem
```python
GET /motoristas/{id}/van/criancas
```
- Retornar lista real de crianças da van
- Filtrar por data/rota

### 2. Persistir Status
- Salvar no banco quais crianças foram selecionadas
- Registrar histórico de embarques/desembarques

### 3. Melhorar Notificação
- Adicionar tempo estimado de chegada
- Mostrar localização no mapa
- Permitir resposta do responsável

### 4. Roteirização
- Otimizar ordem das paradas
- Calcular rotas eficientes
- Mostrar no mapa

---

## 📞 Suporte

Para dúvidas ou problemas:
1. Verificar se token FCM está salvo no banco
2. Testar endpoint via Swagger: `/docs`
3. Verificar logs do Firebase Console

---

**Status:** ✅ **Funcionalidade Implementada**  
**Data:** Março 2026  
**Versão:** 1.0.0
