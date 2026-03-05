# 📱 Melhorias de Qualidade - Aplicação Flutter

## Problemas Identificados e Correções

### 1. setState() no build() - LoginScreen

**Problema:** O botão de visibilidade da senha usa `setState()` dentro do build, o que pode causar rebuilds desnecessários.

**Solução:** Usar `ValueNotifier` ou extrair para widget separado.

```dart
// ANTES (problemático)
IconButton(
  onPressed: () {
    setState(() {
      _obscurePassword = !_obscurePassword;
    });
  },
)

// DEPOIS (otimizado com ValueNotifier)
final _obscurePasswordNotifier = ValueNotifier<bool>(true);

@override
void dispose() {
  _obscurePasswordNotifier.dispose();
  super.dispose();
}

// No build:
ValueListenableBuilder<bool>(
  valueListenable: _obscurePasswordNotifier,
  builder: (context, obscure, _) => IconButton(
    onPressed: () => _obscurePasswordNotifier.value = !obscure,
    icon: Icon(
      obscure ? Icons.visibility : Icons.visibility_off,
      color: Colors.grey,
    ),
  ),
)
```

### 2. Complexidade Ciclomática Alta

**Problema:** Widgets com muitos níveis de aninhamento (>10 níveis).

**Solução:** Extrair widgets menores e usar métodos de construção.

```dart
// ANTES (complexo)
Widget build(BuildContext context) {
  return Scaffold(
    body: Column(
      children: [
        // 10+ níveis de aninhamento...
      ],
    ),
  );
}

// DEPOIS (refatorado)
Widget build(BuildContext context) {
  return Scaffold(
    body: Column(
      children: [
        _buildHeader(),
        _buildForm(),
        _buildButtons(),
      ],
    ),
  );
}

Widget _buildHeader() {
  return const SizedBox(
    height: 40,
    child: Icon(Icons.lock_person, size: 80),
  );
}

Widget _buildForm() {
  return Form(
    key: _formKey,
    child: Column(
      children: [
        _buildEmailField(),
        _buildPasswordField(),
      ],
    ),
  );
}
```

### 3. Documentação Faltando

**Solução:** Adicionar dartdoc em todas as classes públicas.

```dart
/// Tela de login da aplicação.
///
/// Permite que usuários autentiquem com e-mail e senha.
///
/// Exemplo de uso:
/// ```dart
/// Navigator.push(
///   context,
///   MaterialPageRoute(builder: (context) => LoginScreen()),
/// );
/// ```
class LoginScreen extends ConsumerStatefulWidget {
  const LoginScreen({super.key});

  @override
  ConsumerState<LoginScreen> createState() => _LoginScreenState();
}
```

### 4. Magic Numbers

**Problema:** Números mágicos espalhados no código (24, 40, 80, 32, etc.)

**Solução:** Criar constantes de tema.

```dart
// lib/core/theme/app_spacing.dart
class AppSpacing {
  static const double xs = 4.0;
  static const double sm = 8.0;
  static const double md = 16.0;
  static const double lg = 24.0;
  static const double xl = 32.0;
  static const double xxl = 40.0;
  static const double xxxl = 48.0;
}

// Uso:
const SizedBox(height: AppSpacing.lg),
```

### 5. Gerenciamento de Estado

**Problema:** Uso excessivo de `setState()` para estado local.

**Solução:** Usar `Riverpod` para estado local quando apropriado.

```dart
// Provider para estado local
final obscurePasswordProvider = StateProvider<bool>((ref) => true);

// Uso:
final obscurePassword = ref.watch(obscurePasswordProvider);
final togglePassword = ref.read(obscurePasswordProvider.notifier);

IconButton(
  onPressed: () => togglePassword.state = !togglePassword.state,
  // ...
)
```

---

## ✅ Checklist de Melhorias

### Performance
- [ ] Extrair widgets complexos em métodos/funções
- [ ] Usar `const` construtores quando possível
- [ ] Implementar `RepaintBoundary` em widgets estáticos
- [ ] Usar `ValueListenableBuilder` para estado local simples

### Qualidade de Código
- [ ] Adicionar dartdoc em todas classes públicas
- [ ] Extrair magic numbers para constantes
- [ ] Reduzir complexidade ciclomática (<5)
- [ ] Máximo 3-4 níveis de aninhamento

### Testes
- [ ] Testes unitários para use cases
- [ ] Testes de widgets para telas principais
- [ ] Testes de integração para fluxos críticos
- [ ] Coverage mínimo de 70%

### Acessibilidade
- [ ] Adicionar `Semantics` widgets
- [ ] Usar `ExcludeSemantics` para elementos decorativos
- [ ] Garantir contraste de cores adequado
- [ ] Suporte a leitores de tela

---

## 📊 Métricas Alvo

| Métrica | Atual | Meta |
|---------|-------|------|
| Complexidade Ciclomática | 14+ | <5 |
| Níveis de Aninhamento | 14 | <4 |
| Magic Numbers | 50+ | <10 |
| Documentação | 10% | 90% |
| Test Coverage | 0% | 70% |

---

## 🚀 Implementação Prioritária

### P1 - Crítico
1. Refatorar `login_screen.dart` (complexidade 14)
2. Refatorar `register_screen.dart` (complexidade 12)
3. Refatorar `add_van_screen.dart` (complexidade 10)

### P2 - Alto
4. Adicionar constantes de tema
5. Extrair widgets reutilizáveis
6. Documentar classes públicas

### P3 - Médio
7. Implementar testes unitários
8. Configurar análise estática no CI
9. Adicionar testes de widget

---

**Data:** 2026-03-01
**Responsável:** AI Assistant
