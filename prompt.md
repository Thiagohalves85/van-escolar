# 🤖 LLM Prompt - Enterprise QA Platform Analysis

## Informações do Relatório

| Campo | Valor |
|-------|-------|
| **Data de Geração** | 2026-03-02T10:58:10.610079 |
| **Projeto Analisado** | Unknown Project |
| **Caminho** | C:\Users\Usuario\Documents\projetos\go\van-escolar |
| **Score de Qualidade** | 29/100 |
| **Total de Issues** | 829 |
| **Issues Críticas** | 8 |
| **Issues Altas** | 4 |
| **Duração da Análise** | 14.25s |

---

## 🎯 Objetivo deste Prompt

Este documento contém uma análise completa de qualidade de código e segurança do projeto.
O LLM deve:

1. **Analisar** todas as issues reportadas
2. **Priorizar** correções baseadas em severidade e impacto
3. **Gerar** código corrigido para cada problema
4. **Explicar** o raciocínio por trás de cada correção
5. **Sugerir** melhorias adicionais não detectadas automaticamente

---


## 📋 Contexto do Projeto

### Tipo de Projeto: **frontend**

### Frontend Detectado
- **Frameworks**: flutter
- **Linguagens**: python, java, dart
- **Arquivos**: 97

### Mobile Detectado
- **Frameworks**: flutter
- **Linguagens**: python, java, dart
- **Arquivos**: 56

### Linguagens Detectadas

- **python**: 42 arquivos (Frameworks: fastapi)
- **java**: 1 arquivos
- **dart**: 50 arquivos (Frameworks: flutter, dio, provider, bloc, firebase)

---


## 📊 Resumo Executivo

### Score Geral: 29/100 - ❌ **CRÍTICO**

### Distribuição de Issues por Severidade

| Severidade | Quantidade | Prioridade |
|------------|------------|------------|
| 🔴 Crítica | 8 | Imediata |
| 🟠 Alta | 4 | 24-48 horas |
| 🟡 Média | 513 | 1 semana |
| 🟢 Baixa | 304 | Backlog |

### Resumo por Stage

| Stage | Status | Issues | Críticas |
|-------|--------|--------|----------|
| Code Review | ❌ | 705 | 2 |
| Static Analysis | ✅ | 9 | 0 |
| Security | ❌ | 99 | 6 |
| Performance | ✅ | 2 | 0 |
| Tests | ✅ | 14 | 0 |

---


## 🔍 Análise Detalhada por Stage

### Code Review

**Status**: ❌ Reprovado

**Métricas**:
- Files Analyzed: 3
- Total Issues: 705
- With Fix Suggestions: 2

**Issues Encontradas (705)**:

#### Categoria: Code Smell

🟢 **Magic number 8080.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 5)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 23)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 8080.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 25)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 30)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 41)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 51)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 60)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 5.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 65)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 73)
   - Sugestão: Consider defining this as a named constant

🟢 **Magic number 50.0 found**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 79)
   - Sugestão: Consider defining this as a named constant

*... e mais 130 issues nesta categoria*

#### Categoria: Complexity

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 293)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 294)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Function is too long (62 lines, max 50)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 110)
   - Sugestão: Consider breaking this function into smaller functions

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 136)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 137)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 138)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 139)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 158)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 159)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

🟡 **Deep nesting detected (depth: 5, max: 4)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 200)
   - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

*... e mais 492 issues nesta categoria*

#### Categoria: Code Quality

🟢 **Magic number 8080 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 5)
   - Sugestão: Define a constant: 8080_VALUE = 8080

🟢 **Magic number 8080 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 25)
   - Sugestão: Define a constant: 8080_VALUE = 8080

🟢 **Magic number 8080 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 6)
   - Sugestão: Define a constant: 8080_VALUE = 8080

🟢 **Magic number 8080 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 33)
   - Sugestão: Define a constant: 8080_VALUE = 8080

🟢 **Magic number 8080 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 5)
   - Sugestão: Define a constant: 8080_VALUE = 8080

🟢 **Magic number 8080 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 40)
   - Sugestão: Define a constant: 8080_VALUE = 8080

🟢 **Magic number 200 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 41)
   - Sugestão: Define a constant: 200_VALUE = 200

🟢 **Magic number 201 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 50)
   - Sugestão: Define a constant: 201_VALUE = 201

🟢 **Magic number 200 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 58)
   - Sugestão: Define a constant: 200_VALUE = 200

🟢 **Magic number 201 - consider using a named constant**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 73)
   - Sugestão: Define a constant: 201_VALUE = 201

*... e mais 34 issues nesta categoria*

#### Categoria: Performance

🟠 **Potential N+1 query pattern - database call inside loop**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 354)
   - Sugestão: Use select_related() or prefetch_related() to batch queries

#### Categoria: Style

🟢 **Line exceeds 120 characters (122 chars)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 21)
   - Sugestão: Consider breaking this line into multiple lines

🟢 **Line exceeds 120 characters (122 chars)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 26)
   - Sugestão: Consider breaking this line into multiple lines

🟢 **Line exceeds 120 characters (134 chars)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 31)
   - Sugestão: Consider breaking this line into multiple lines

🟢 **Line exceeds 120 characters (122 chars)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 36)
   - Sugestão: Consider breaking this line into multiple lines

#### Categoria: Documentation

🟢 **Missing library directive or file documentation**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\main.dart` (linha 1)
   - Sugestão: Add a library directive or documentation comment at the beginning of the file

🟢 **Public classes without documentation comments (///)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\main.dart`
   - Sugestão: Use /// for Dart documentation comments on public APIs

🟢 **Missing library directive or file documentation**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 1)
   - Sugestão: Add a library directive or documentation comment at the beginning of the file

🟢 **Missing library directive or file documentation**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 1)
   - Sugestão: Add a library directive or documentation comment at the beginning of the file

🟢 **Missing library directive or file documentation**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 1)
   - Sugestão: Add a library directive or documentation comment at the beginning of the file

🟢 **Public classes without documentation comments (///)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`
   - Sugestão: Use /// for Dart documentation comments on public APIs

🟢 **Missing library directive or file documentation**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 1)
   - Sugestão: Add a library directive or documentation comment at the beginning of the file

🟢 **Public classes without documentation comments (///)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`
   - Sugestão: Use /// for Dart documentation comments on public APIs

🟢 **Missing library directive or file documentation**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 1)
   - Sugestão: Add a library directive or documentation comment at the beginning of the file

🟢 **Public classes without documentation comments (///)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart`
   - Sugestão: Use /// for Dart documentation comments on public APIs

*... e mais 2 issues nesta categoria*

#### Categoria: Infinite Loop

🔴 **setState() in build() method - causes infinite rebuild loop**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`
   - Sugestão: Move setState to event handlers or callbacks

🔴 **setState() in build() method - causes infinite rebuild loop**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`
   - Sugestão: Move setState to event handlers or callbacks


---

### Static Analysis

**Status**: ✅ Aprovado

**Métricas**:
- Total Files: 10
- Total Lines: 1168
- Total Classes: 0
- Total Functions: 0
- Avg Complexity: 0

**Issues Encontradas (9)**:

#### Categoria: Unused Code

🟢 **Import 'Timeouts' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 24)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'Settings' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 22)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'JWTConfig' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 23)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'timedelta' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 7)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'RefreshToken' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 17)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'Responsavel' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 18)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'Crianca' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 18)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'VinculoResponsavelCrianca' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 18)
   - Sugestão: Remove unused imports to keep code clean

🟢 **Import 'TipoVinculo' appears to be unused**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 19)
   - Sugestão: Remove unused imports to keep code clean


---

### Security

**Status**: ❌ Reprovado

**Métricas**:
- Files Scanned: 0
- Secrets Found: 6
- Sql Injection Risks: 0
- Xss Risks: 0
- Command Injection Risks: 0

**Issues Encontradas (99)**:

#### Categoria: Secrets

🔴 **Hardcoded secret detected**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\setup.sh`
   - Sugestão: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)

🔴 **Hardcoded secret detected**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\terraform.tfvars.example`
   - Sugestão: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)

🔴 **Hardcoded password detected**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`
   - Sugestão: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)

🔴 **Hardcoded secret detected**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`
   - Sugestão: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)

🔴 **Hardcoded password detected**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`
   - Sugestão: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)

🔴 **Hardcoded secret detected**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`
   - Sugestão: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)

#### Categoria: Validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 125)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 127)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 128)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 145)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 147)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 148)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 159)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 169)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 186)
   - Sugestão: Use proper exception handling for validation

🟢 **assert statements can be disabled with -O flag**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 202)
   - Sugestão: Use proper exception handling for validation

*... e mais 83 issues nesta categoria*


---

### Performance

**Status**: ✅ Aprovado

**Métricas**:
- Files Analyzed: 21
- Potential Bottlenecks: 0
- Resource Leak Risks: 0
- Inefficient Queries: 0

**Issues Encontradas (2)**:

#### Categoria: Performance

🟠 **setState() called inside build() method can cause infinite rebuild loops**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`
   - Sugestão: Move setState() calls to event handlers or use state management solutions like Provider, Bloc, or GetX

🟠 **setState() called inside build() method can cause infinite rebuild loops**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`
   - Sugestão: Move setState() calls to event handlers or use state management solutions like Provider, Bloc, or GetX


---

### Tests

**Status**: ✅ Aprovado

**Métricas**:
- Test Files Found: 9
- Test Count: 57
- Coverage: 0
- Assertions Count: 127
- Mocks Count: 2

**Issues Encontradas (14)**:

#### Categoria: Test Quality

🟢 **Test file seems too small (may be incomplete)**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\__init__.py`
   - Sugestão: Add more comprehensive tests

🟡 **Test 'test_engine' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_session' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_settings' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_login_invalid_credentials_raises_error' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_login_wrong_password_raises_error' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_engine' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_session' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_settings' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`
   - Sugestão: Add assertions to verify expected behavior

🟡 **Test 'test_engine' has no assertions**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`
   - Sugestão: Add assertions to verify expected behavior

*... e mais 3 issues nesta categoria*

#### Categoria: Coverage

🟠 **No test files found for java code**
   - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar`
   - Sugestão: Add test files following the pattern: ['*Test.java', '*Tests.java', 'test/**/*.java']


---



## 📋 Issues Agrupadas por Severidade

### 🔴 Issues Críticas (Ação Imediata Requerida)

- **[Code Review]** setState() in build() method - causes infinite rebuild loop
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`

- **[Code Review]** setState() in build() method - causes infinite rebuild loop
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`

- **[Security]** Hardcoded secret detected
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\setup.sh`

- **[Security]** Hardcoded secret detected
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\terraform.tfvars.example`

- **[Security]** Hardcoded password detected
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`

- **[Security]** Hardcoded secret detected
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`

- **[Security]** Hardcoded password detected
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`

- **[Security]** Hardcoded secret detected
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`

### 🟠 Issues Altas (Ação em 24-48 horas)

- **[Code Review]** Potential N+1 query pattern - database call inside loop
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 354)

- **[Performance]** setState() called inside build() method can cause infinite rebuild loops
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`

- **[Performance]** setState() called inside build() method can cause infinite rebuild loops
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`

- **[Tests]** No test files found for java code
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar`

### 🟡 Issues Médias (Ação em 1 semana)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 293)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 294)

- **[Code Review]** Function is too long (62 lines, max 50)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 110)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 136)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 137)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 138)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 139)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 158)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 159)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 200)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 201)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 212)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 213)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 223)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 224)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 257)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 258)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 259)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 260)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 139)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 140)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 141)

- **[Code Review]** Function 'test_complete_responsavel_flow' is too long (62 lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 110)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 28)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 31)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 74)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 75)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 92)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 93)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 98)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 99)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 128)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 12)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 13)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 14)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 44)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 45)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 46)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 47)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 55)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 56)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 57)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 58)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 65)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 66)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 67)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 68)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 69)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 70)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 71)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 72)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 73)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 11)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 12)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 13)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 22)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 23)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 24)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 33)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 34)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 35)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 36)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 37)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 38)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 39)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 40)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 41)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 16)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 17)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 18)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 19)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 20)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 21)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 34)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 35)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 36)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 37)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 38)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 39)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 54)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 55)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 56)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 57)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 58)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 59)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 60)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 61)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 62)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 78)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 79)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 80)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 81)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 82)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 83)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 84)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 85)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 86)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 100)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 101)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 102)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 103)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 104)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 105)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 106)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 116)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 117)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 118)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 119)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 120)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 121)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 35)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 46)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 47)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 48)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 49)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 50)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 53)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 54)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 55)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 56)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 57)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 58)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 59)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 60)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 61)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 62)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 63)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 64)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 65)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 66)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 67)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 68)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 69)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 70)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 71)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 72)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 73)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 74)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 75)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 76)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 77)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 78)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 79)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 80)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 81)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 82)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 83)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 84)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 85)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 86)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 87)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 88)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 89)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 90)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 91)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 92)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 93)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 94)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 95)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 96)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 97)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 98)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 99)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 100)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 101)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 102)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 103)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 104)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 105)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 106)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 107)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 108)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 109)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 110)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 111)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 112)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 113)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 114)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 115)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 116)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 117)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 118)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 68)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 69)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 95)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 96)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 97)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 98)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 99)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 100)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 101)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 102)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 103)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 104)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 105)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 106)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 107)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 108)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 109)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 110)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 120)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 121)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 130)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 131)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 132)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 133)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 134)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 135)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 136)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 147)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 148)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 158)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 159)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 160)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 161)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 162)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 163)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 164)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 165)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 166)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 167)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 168)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 169)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 170)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 171)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 172)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 173)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 174)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 175)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 176)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 177)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 187)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 188)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 189)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 190)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 191)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 192)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 201)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 202)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 40)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 41)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 42)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 43)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 44)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 45)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 46)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 48)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 49)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 50)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 51)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 52)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 53)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 54)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 56)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 57)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 58)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 59)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 60)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 61)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 62)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 63)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 68)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 69)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 70)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 74)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 75)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 76)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 77)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 78)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 79)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 96)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 97)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 98)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 99)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 100)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 103)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 104)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 105)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 106)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 107)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 108)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 109)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 110)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 111)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 112)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 113)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 114)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 115)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 116)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 117)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 118)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 119)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 120)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 121)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 122)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 123)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 124)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 125)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 126)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 127)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 128)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 129)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 130)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 131)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 132)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 133)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 134)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 135)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 136)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 137)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 138)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 139)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 140)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 141)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 142)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 143)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 144)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 145)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 146)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 147)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 148)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 149)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 150)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 151)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 152)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 153)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 154)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 155)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 156)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 157)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 158)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 159)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 160)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 161)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 162)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 163)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 164)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 165)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 166)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 167)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 168)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 169)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 170)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 171)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 172)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 173)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 174)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 175)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 176)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 177)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 178)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 179)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 180)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 181)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 182)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 183)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 184)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 185)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 186)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 187)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 188)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 189)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 190)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 191)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 192)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 193)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 194)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 195)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 196)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 197)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 198)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 199)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 200)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 201)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 202)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 203)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 204)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 205)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 206)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 207)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 208)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 209)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 210)

- **[Code Review]** Deep nesting detected (depth: 14, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 211)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 212)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 213)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 214)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 215)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 216)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 217)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 218)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 219)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 220)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 221)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 222)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 223)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 224)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 225)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 226)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 227)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 228)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 229)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 230)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 231)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 232)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 233)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 234)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 235)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 236)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 237)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 238)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 239)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 240)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 241)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 12)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 13)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 14)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 15)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 16)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 19)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 20)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 21)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 22)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 23)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 24)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 25)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 26)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 27)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 28)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 29)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 30)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 31)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 32)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 33)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 34)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 35)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 36)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 37)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 38)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 39)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 40)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 41)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 42)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 43)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 44)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 45)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 46)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 47)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 48)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 71)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 72)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 73)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 74)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 75)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 76)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 77)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 78)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 79)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 80)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 81)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 82)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 83)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 84)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 85)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 86)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 87)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 88)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 89)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 90)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 91)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 92)

- **[Code Review]** Deep nesting detected (depth: 13, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 93)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 94)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 95)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 96)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 97)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 98)

- **[Code Review]** Deep nesting detected (depth: 12, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 99)

- **[Code Review]** Deep nesting detected (depth: 11, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 100)

- **[Code Review]** Deep nesting detected (depth: 10, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 101)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 102)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 103)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 104)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 105)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 106)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 107)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 13)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 14)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 15)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 16)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 17)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 18)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 19)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 20)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 21)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 22)

- **[Code Review]** Deep nesting detected (depth: 9, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 23)

- **[Code Review]** Deep nesting detected (depth: 8, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 24)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 25)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 26)

- **[Code Review]** Deep nesting detected (depth: 7, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 27)

- **[Code Review]** Deep nesting detected (depth: 6, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 28)

- **[Code Review]** Deep nesting detected (depth: 5, max: 4)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 29)

- **[Tests]** Test 'test_engine' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`

- **[Tests]** Test 'test_session' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`

- **[Tests]** Test 'test_settings' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`

- **[Tests]** Test 'test_login_invalid_credentials_raises_error' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`

- **[Tests]** Test 'test_login_wrong_password_raises_error' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`

- **[Tests]** Test 'test_engine' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`

- **[Tests]** Test 'test_session' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`

- **[Tests]** Test 'test_settings' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`

- **[Tests]** Test 'test_engine' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`

- **[Tests]** Test 'test_session' has no assertions
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`

### 🟢 Issues Baixas (Backlog)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 5)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 23)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 25)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 30)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 41)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 51)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 60)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 65)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 73)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 79)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 6)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 31)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 33)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 38)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 49)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 61)

- **[Code Review]** Magic number 50.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 66)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 5)

- **[Code Review]** Magic number 60.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 32)

- **[Code Review]** Magic number 60.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 34)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 40)

- **[Code Review]** Magic number 200.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 41)

- **[Code Review]** Magic number 201.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 50)

- **[Code Review]** Magic number 3.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 53)

- **[Code Review]** Magic number 200.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 58)

- **[Code Review]** Magic number 30.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 61)

- **[Code Review]** Magic number 4.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 65)

- **[Code Review]** Magic number 201.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 73)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 76)

- **[Code Review]** Magic number 201.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 83)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 88)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 91)

- **[Code Review]** Magic number 201.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 95)

- **[Code Review]** Magic number 201.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 96)

- **[Code Review]** Magic number 7.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 99)

- **[Code Review]** Magic number 200.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 101)

- **[Code Review]** Magic number 8.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 105)

- **[Code Review]** Magic number 3.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 107)

- **[Code Review]** Magic number 200.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 110)

- **[Code Review]** Magic number 9.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 113)

- **[Code Review]** Magic number 200.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 115)

- **[Code Review]** Magic number 60.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 118)

- **[Code Review]** Magic number 60.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 120)

- **[Code Review]** Magic number 60.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 128)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py` (linha 24)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py` (linha 27)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py` (linha 34)

- **[Code Review]** Magic number 200.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 21)

- **[Code Review]** Magic number 201.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 22)

- **[Code Review]** Magic number 202.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 23)

- **[Code Review]** Magic number 204.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 24)

- **[Code Review]** Magic number 301.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 27)

- **[Code Review]** Magic number 302.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 28)

- **[Code Review]** Magic number 303.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 29)

- **[Code Review]** Magic number 304.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 30)

- **[Code Review]** Magic number 400.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 33)

- **[Code Review]** Magic number 401.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 34)

- **[Code Review]** Magic number 403.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 35)

- **[Code Review]** Magic number 404.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 36)

- **[Code Review]** Magic number 405.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 37)

- **[Code Review]** Magic number 409.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 38)

- **[Code Review]** Magic number 422.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 39)

- **[Code Review]** Magic number 429.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 40)

- **[Code Review]** Magic number 500.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 43)

- **[Code Review]** Magic number 502.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 44)

- **[Code Review]** Magic number 503.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 45)

- **[Code Review]** Magic number 504.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 46)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 73)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 84)

- **[Code Review]** Magic number 15.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 126)

- **[Code Review]** Magic number 7.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 127)

- **[Code Review]** Magic number 8080.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 139)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 154)

- **[Code Review]** Magic number 30.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 155)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 262)

- **[Code Review]** Magic number 7.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 283)

- **[Code Review]** Magic number 3.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 293)

- **[Code Review]** Magic number 3.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 158)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 357)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 358)

- **[Code Review]** Magic number 5.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 156)

- **[Code Review]** Magic number 2015.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 225)

- **[Code Review]** Magic number 2015.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 249)

- **[Code Review]** Magic number 2016.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 257)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 5)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (linha 25)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 6)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py` (linha 33)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 5)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 40)

- **[Code Review]** Magic number 200 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 41)

- **[Code Review]** Magic number 201 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 50)

- **[Code Review]** Magic number 200 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 58)

- **[Code Review]** Magic number 201 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 73)

- **[Code Review]** Magic number 201 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 83)

- **[Code Review]** Magic number 201 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 95)

- **[Code Review]** Magic number 201 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 96)

- **[Code Review]** Magic number 200 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 101)

- **[Code Review]** Magic number 200 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 110)

- **[Code Review]** Magic number 200 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py` (linha 115)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py` (linha 24)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py` (linha 27)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py` (linha 34)

- **[Code Review]** Magic number 200 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 21)

- **[Code Review]** Magic number 201 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 22)

- **[Code Review]** Magic number 202 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 23)

- **[Code Review]** Magic number 204 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 24)

- **[Code Review]** Magic number 301 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 27)

- **[Code Review]** Magic number 302 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 28)

- **[Code Review]** Magic number 303 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 29)

- **[Code Review]** Magic number 304 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 30)

- **[Code Review]** Magic number 400 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 33)

- **[Code Review]** Magic number 401 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 34)

- **[Code Review]** Magic number 403 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 35)

- **[Code Review]** Magic number 404 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 36)

- **[Code Review]** Magic number 405 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 37)

- **[Code Review]** Magic number 409 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 38)

- **[Code Review]** Magic number 422 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 39)

- **[Code Review]** Magic number 429 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 40)

- **[Code Review]** Magic number 500 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 43)

- **[Code Review]** Magic number 502 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 44)

- **[Code Review]** Magic number 503 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 45)

- **[Code Review]** Magic number 504 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 46)

- **[Code Review]** Magic number 8080 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py` (linha 139)

- **[Code Review]** Magic number 2015 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 225)

- **[Code Review]** Magic number 2015 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 249)

- **[Code Review]** Magic number 2016 - consider using a named constant
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 257)

- **[Code Review]** Line exceeds 120 characters (122 chars)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 21)

- **[Code Review]** Line exceeds 120 characters (122 chars)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 26)

- **[Code Review]** Line exceeds 120 characters (134 chars)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 31)

- **[Code Review]** Line exceeds 120 characters (122 chars)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (linha 36)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\main.dart` (linha 1)

- **[Code Review]** Public classes without documentation comments (///)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\main.dart`

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart` (linha 107)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 1)

- **[Code Review]** Magic number 401.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 18)

- **[Code Review]** Magic number 401.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 19)

- **[Code Review]** Magic number 401.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 21)

- **[Code Review]** Magic number 403.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 25)

- **[Code Review]** Magic number 403.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 26)

- **[Code Review]** Magic number 403.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 27)

- **[Code Review]** Magic number 429.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 31)

- **[Code Review]** Magic number 429.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 32)

- **[Code Review]** Magic number 429.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 33)

- **[Code Review]** Magic number 500.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 37)

- **[Code Review]** Magic number 500.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 38)

- **[Code Review]** Magic number 400.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart` (linha 70)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (linha 1)

- **[Code Review]** Possible duplicate code (2 identical lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 59)

- **[Code Review]** Possible duplicate code (2 identical lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart` (linha 83)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 1)

- **[Code Review]** Public classes without documentation comments (///)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 54)

- **[Code Review]** Magic number 40.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 60)

- **[Code Review]** Magic number 80.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 63)

- **[Code Review]** Magic number 32.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 66)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 78)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 99)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 101)

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 103)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 110)

- **[Code Review]** Possible duplicate code (3 identical lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (linha 114)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 84)

- **[Code Review]** Possible duplicate code (3 identical lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart` (linha 106)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 1)

- **[Code Review]** Public classes without documentation comments (///)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 104)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 120)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 132)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 144)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 157)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 170)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 175)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 191)

- **[Code Review]** Magic number 6.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 193)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 195)

- **[Code Review]** Magic number 32.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 226)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 233)

- **[Code Review]** Possible duplicate code (3 identical lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart` (linha 237)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 1)

- **[Code Review]** Public classes without documentation comments (///)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart`

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 19)

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 23)

- **[Code Review]** Magic number 48.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 28)

- **[Code Review]** Magic number 16.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 72)

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 74)

- **[Code Review]** Magic number 12.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 78)

- **[Code Review]** Magic number 32.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 83)

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 85)

- **[Code Review]** Magic number 18.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 94)

- **[Code Review]** Magic number 4.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 96)

- **[Code Review]** Magic number 20.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 104)

- **[Code Review]** Possible duplicate code (2 identical lines)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart` (linha 105)

- **[Code Review]** Missing library directive or file documentation
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 1)

- **[Code Review]** Public classes without documentation comments (///)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart`

- **[Code Review]** Magic number 80.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 16)

- **[Code Review]** Magic number 24.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 17)

- **[Code Review]** Magic number 32.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 21)

- **[Code Review]** Magic number 48.0 found
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart` (linha 26)

- **[Static Analysis]** Import 'Timeouts' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 24)

- **[Static Analysis]** Import 'Settings' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 22)

- **[Static Analysis]** Import 'JWTConfig' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 23)

- **[Static Analysis]** Import 'timedelta' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 7)

- **[Static Analysis]** Import 'RefreshToken' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 17)

- **[Static Analysis]** Import 'Responsavel' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 18)

- **[Static Analysis]** Import 'Crianca' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 18)

- **[Static Analysis]** Import 'VinculoResponsavelCrianca' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 18)

- **[Static Analysis]** Import 'TipoVinculo' appears to be unused
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 19)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 125)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 127)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 128)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 145)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 147)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 148)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 159)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 169)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 186)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 202)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 204)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 205)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 206)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 207)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 215)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 220)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 222)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 223)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 224)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 247)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 249)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 250)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 251)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 269)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 271)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 272)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 297)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 327)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 340)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 353)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 384)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 386)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 387)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 405)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (linha 406)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 118)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 126)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 143)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 151)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 152)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 163)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 170)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 182)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 189)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 205)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 206)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 217)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 228)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 239)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 246)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 264)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 272)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 285)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 291)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 328)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 346)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 347)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (linha 361)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 107)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 108)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 109)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 110)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 111)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 122)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 123)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 156)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 159)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 160)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 161)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 162)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 163)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 164)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 165)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 206)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 207)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 208)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 209)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 230)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 231)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 232)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 233)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 265)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 266)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 290)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 291)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 310)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 311)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 330)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 331)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 359)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 360)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 387)

- **[Security]** assert statements can be disabled with -O flag
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (linha 388)

- **[Tests]** Test file seems too small (may be incomplete)
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\__init__.py`

- **[Tests]** Multiple magic numbers found in tests
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`

- **[Tests]** Multiple magic numbers found in tests
  - Arquivo: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart`



## 🛠️ Correções Detalhadas

### Segredos e credenciais expostas

**Severidade**: CRÍTICA


# Correção Sugerida para Segredos Expostos

## Problema
Foram detectados segredos, credenciais ou tokens expostos no código.

## Solução
1. **Remova imediatamente** os segredos do código
2. **Use variáveis de ambiente**:
   ```python
   import os
   DATABASE_URL = os.getenv('DATABASE_URL')
   API_KEY = os.getenv('API_KEY')
   ```

3. **Use um gerenciador de secrets**:
   - AWS Secrets Manager
   - HashiCorp Vault
   - Azure Key Vault

4. **Adicione ao .gitignore**:
   ```
   .env
   .env.local
   *.secret
   credentials.json
   ```

5. **Rotação de credenciais**:
   - Altere TODAS as credenciais expostas
   - Revogue tokens e chaves de API
   - Atualize senhas de banco de dados

---

### Problemas de Performance

**Severidade**: MÉDIA


# Correção Sugerida para Performance

## Problema
Foram detectados problemas de performance.

## Soluções:

### Python
1. **Evite string concatenation em loops**:
   ```python
   # ❌ LENTO
   result = ""
   for item in items:
       result += str(item)
   
   # ✅ RÁPIDO
   result = "".join(str(item) for item in items)
   ```

2. **Use generators**:
   ```python
   # ❌ MEMória intensivo
   squares = [x**2 for x in range(1000000)]
   
   # ✅ Generator
   squares = (x**2 for x in range(1000000))
   ```

3. **Cache de resultados**:
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=128)
   def expensive_computation(n: int) -> int:
       return n ** 2
   ```

---



## 📋 Plano de Ação Prioritário

### Prioridade 1: Imediata (Hoje)

🔴 **8 issues críticas** devem ser resolvidas imediatamente:

1. **Segredos Expostos**: Revogue todas as credenciais expostas
2. **SQL Injection**: Corrija todas as consultas vulneráveis
3. **Command Injection**: Remova execução de comandos com input de usuário
4. **Configurações Críticas**: Corrija configurações de segurança

### Prioridade 2: Curto Prazo (24-48 horas)

🟠 **4 issues altas** devem ser resolvidas em 24-48 horas:

1. **XSS**: Implemente escape de output
2. **Configurações DevOps**: Corrija security contexts e resource limits
3. **Error Handling**: Melhore tratamento de erros

### Prioridade 3: Médio Prazo (1 semana)

🟡 **513 issues médias** devem ser resolvidas em 1 semana:

1. **Code Quality**: Adicione docstrings e type hints
2. **Performance**: Otimize operações ineficientes
3. **Best Practices**: Siga convenções do framework

### Prioridade 4: Backlog (Sprint Planning)

🟢 Issues baixas e informações podem ser agendadas para sprints futuras.

---


## 🤖 Instruções para o LLM

### Contexto

Você é um especialista em desenvolvimento de software, segurança, e DevOps.
Sua tarefa é analisar as issues reportadas e fornecer correções completas.

### Tarefas Requeridas

1. **Análise de Impacto**
   - Para cada issue crítica e alta, explique o impacto potencial
   - Estime o risco de segurança ou operacional
   - Identifique possíveis vetores de ataque ou falhas

2. **Correções de Código**
   - Forneça código completo e funcional para cada correção
   - Use blocks de código com syntax highlighting
   - Inclua comentários explicando mudanças importantes
   - Mantenha compatibilidade com o código existente

3. **Explicações Detalhadas**
   - Explique POR QUE cada mudança é necessária
   - Descreva o que aconteceria se a issue não fosse corrigida
   - Referencie OWASP, CWE, ou outros padrões quando aplicável

4. **Testes**
   - Sugira testes para validar cada correção
   - Inclua casos de teste para edge cases
   - Recomende testes de segurança específicos

5. **Prevenção**
   - Sugira ferramentas de prevenção (pre-commit hooks, linters)
   - Recomende configurações de CI/CD para detecção precoce
   - Indique políticas de code review para evitar regressão

### Formato de Saída Esperado

Para cada issue, forneça:

```markdown
### [Issue Title]

**Severidade**: [Critical/High/Medium/Low]
**Categoria**: [Security/Performance/Code Quality/etc.]

#### Impacto
[Descrição do impacto]

#### Código Original (Problemático)
```python
# código original
```

#### Código Corrigido
```python
# código corrigido com comentários
```

#### Explicação
[Por que esta correção resolve o problema]

#### Testes Sugeridos
```python
# testes para validar a correção
```

#### Prevenção
[Como evitar este problema no futuro]
```

### Restrições

- **Não** remova funcionalidades existentes sem justificativa
- **Mantenha** a compatibilidade com versões anteriores quando possível
- **Priorize** segurança sem comprometer usabilidade
- **Documente** todas as mudanças significativas
- **Siga** as convenções de código do projeto

### Critérios de Sucesso

1. Todas as issues críticas e altas foram corrigidas
2. O código corrigido é funcional e testável
3. As explicações são claras e educativas
4. As soluções seguem best practices da indústria
5. O plano de prevenção é prático e implementável

---

## 📎 Anexos

### Arquivos do Projeto para Referência

Liste aqui os arquivos principais do projeto que o LLM deve considerar:

- `C:\Users\Usuario\Documents\projetos\go\van-escolar`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\main.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\errors\error_handler_test.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\main.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_debug.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_full.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\__init__.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\setup.sh`
- `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\terraform.tfvars.example`

---

*Relatório gerado automaticamente pelo Enterprise QA Platform em 2026-03-02T10:58:10.610079*
