
# Relatorio - Enterprise QA Platform

**Projeto:** Unknown Project
**Caminho:** C:\Users\Usuario\Documents\projetos\go\van-escolar
**Gerado em:** 2026-03-02T10:58:10.441055
**Duracao da Analise:** 14.25s

---


## Resumo Executivo

**Pontuacao de Qualidade: 29/100**

**Status: [CRITICAL] Ruim**

**Tipo de Projeto:** Frontend


### Frontend

- **Frameworks:** flutter
- **Linguagens:** python, java, dart
- **Arquivos:** 97


### Mobile

- **Frameworks:** flutter
- **Linguagens:** python, java, dart
- **Arquivos:** 56



---

## Análise Detalhada do Code Review

**Total de Problemas:** 705

- Críticos: 2
- Altos: 1
- Médios: 503
- Baixos: 199

### Problemas por Categoria

- **Complexidade de Código**: 502 ocorrências
- **Code Smells (Maus Cheiros de Código)**: 140 ocorrências
- **code_quality**: 44 ocorrências
- **Documentação**: 12 ocorrências
- **Estilo de Código**: 4 ocorrências
- **Risco de Loop Infinito**: 2 ocorrências
- **performance**: 1 ocorrências

### Melhorias Necessárias por Categoria

#### Complexidade de Código (502 problemas)

**Como Melhorar:**
- Quebre funções grandes em funções menores (máximo 20-30 linhas)
- Reduza aninhamento usando early returns ou guard clauses
- Extraia lógica complexa para métodos privados com nomes descritivos
- Considere usar padrões como Strategy ou Command para lógica condicional complexa

**Exemplos:**

- **MEDIUM** [Deep nesting detected (depth: 5, max: 4)]
  - Arquivo: `\python\tests\test_api.py` (Linha 293)
  - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

- **MEDIUM** [Deep nesting detected (depth: 5, max: 4)]
  - Arquivo: `\python\tests\test_api.py` (Linha 294)
  - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

- **MEDIUM** [Function is too long (62 lines, max 50)]
  - Arquivo: `\python\tests\test_integration.py` (Linha 110)
  - Sugestão: Consider breaking this function into smaller functions

- **MEDIUM** [Deep nesting detected (depth: 5, max: 4)]
  - Arquivo: `\python\tests\test_integration.py` (Linha 136)
  - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

- **MEDIUM** [Deep nesting detected (depth: 5, max: 4)]
  - Arquivo: `\python\tests\test_integration.py` (Linha 137)
  - Sugestão: Consider refactoring to reduce nesting (early returns, guard clauses)

#### Code Smells (Maus Cheiros de Código) (140 problemas)

**Como Melhorar:**
- Substitua números mágicos por constantes nomeadas
- Elimine código duplicado extraindo para funções/métodos reutilizáveis
- Mantenha classes e métodos com única responsabilidade
- Use nomes descritivos para variáveis, funções e classes

**Exemplos:**

- **LOW** [Magic number 8080.0 found]
  - Arquivo: `\python\test_api.py` (Linha 5)
  - Sugestão: Consider defining this as a named constant

- **LOW** [Magic number 50.0 found]
  - Arquivo: `\python\test_api.py` (Linha 23)
  - Sugestão: Consider defining this as a named constant

- **LOW** [Magic number 8080.0 found]
  - Arquivo: `\python\test_api.py` (Linha 25)
  - Sugestão: Consider defining this as a named constant

- **LOW** [Magic number 50.0 found]
  - Arquivo: `\python\test_api.py` (Linha 30)
  - Sugestão: Consider defining this as a named constant

- **LOW** [Magic number 50.0 found]
  - Arquivo: `\python\test_api.py` (Linha 41)
  - Sugestão: Consider defining this as a named constant

#### code_quality (44 problemas)



**Exemplos:**

- **LOW** [Magic number 8080 - consider using a named constant]
  - Arquivo: `\python\test_api.py` (Linha 5)
  - Sugestão: Define a constant: 8080_VALUE = 8080

- **LOW** [Magic number 8080 - consider using a named constant]
  - Arquivo: `\python\test_api.py` (Linha 25)
  - Sugestão: Define a constant: 8080_VALUE = 8080

- **LOW** [Magic number 8080 - consider using a named constant]
  - Arquivo: `\python\test_debug.py` (Linha 6)
  - Sugestão: Define a constant: 8080_VALUE = 8080

- **LOW** [Magic number 8080 - consider using a named constant]
  - Arquivo: `\python\test_debug.py` (Linha 33)
  - Sugestão: Define a constant: 8080_VALUE = 8080

- **LOW** [Magic number 8080 - consider using a named constant]
  - Arquivo: `\python\test_full.py` (Linha 5)
  - Sugestão: Define a constant: 8080_VALUE = 8080

#### Documentação (12 problemas)

**Como Melhorar:**
- Adicione docstrings em todos os módulos, classes e funções públicas
- Use comentários para explicar o 'porquê', não o 'como'
- Mantenha a documentação atualizada com as mudanças no código
- Considere usar ferramentas como Swagger/OpenAPI para APIs

**Exemplos:**

- **LOW** [Missing library directive or file documentation]
  - Arquivo: `\mobile\van_escolar\lib\main.dart` (Linha 1)
  - Sugestão: Add a library directive or documentation comment at the beginning of the file

- **LOW** [Public classes without documentation comments (///)]
  - Arquivo: `\mobile\van_escolar\lib\main.dart`
  - Sugestão: Use /// for Dart documentation comments on public APIs

- **LOW** [Missing library directive or file documentation]
  - Arquivo: `\mobile\van_escolar\test\core\errors\error_handler_test.dart` (Linha 1)
  - Sugestão: Add a library directive or documentation comment at the beginning of the file

- **LOW** [Missing library directive or file documentation]
  - Arquivo: `\mobile\van_escolar\test\core\widgets\loading_overlay_test.dart` (Linha 1)
  - Sugestão: Add a library directive or documentation comment at the beginning of the file

- **LOW** [Missing library directive or file documentation]
  - Arquivo: `\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart` (Linha 1)
  - Sugestão: Add a library directive or documentation comment at the beginning of the file

#### Estilo de Código (4 problemas)

**Como Melhorar:**
- Siga o guia de estilo da linguagem (PEP 8, Effective Go, etc.)
- Mantenha linhas com máximo de 120 caracteres
- Use formatação consistente (espaços, tabs, indentação)
- Configure linters e formatters automáticos (black, gofmt, prettier)

**Exemplos:**

- **LOW** [Line exceeds 120 characters (122 chars)]
  - Arquivo: `\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (Linha 21)
  - Sugestão: Consider breaking this line into multiple lines

- **LOW** [Line exceeds 120 characters (122 chars)]
  - Arquivo: `\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (Linha 26)
  - Sugestão: Consider breaking this line into multiple lines

- **LOW** [Line exceeds 120 characters (134 chars)]
  - Arquivo: `\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (Linha 31)
  - Sugestão: Consider breaking this line into multiple lines

- **LOW** [Line exceeds 120 characters (122 chars)]
  - Arquivo: `\mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java` (Linha 36)
  - Sugestão: Consider breaking this line into multiple lines

#### Risco de Loop Infinito (2 problemas)

**Como Melhorar:**
- Revise condições de loop para garantir terminação
- Adicione limites máximos de iteração quando apropriado
- Em Flutter, nunca chame setState() dentro do método build()
- Use ferramentas de análise estática para detectar loops problemáticos

**Exemplos:**

- **CRITICAL** [setState() in build() method - causes infinite rebuild loop]
  - Arquivo: `\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`
  - Sugestão: Move setState to event handlers or callbacks

- **CRITICAL** [setState() in build() method - causes infinite rebuild loop]
  - Arquivo: `\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`
  - Sugestão: Move setState to event handlers or callbacks

#### performance (1 problemas)



**Exemplos:**

- **HIGH** [Potential N+1 query pattern - database call inside loop]
  - Arquivo: `\python\tests\test_integration.py` (Linha 354)
  - Sugestão: Use select_related() or prefetch_related() to batch queries


---

## Pontuacao de Qualidade

```
Score: 29/100

[================--------------------------------] <60% (Ruim)

```

### Distribuicao por Severidade

| Critico | Alto | Medio | Baixo |
|----------|----------|----------|----------|
| 8 | 4 | 513 | 304 |

---

## Resultados do Pipeline


### Code Review

**Status:** Falhou  
**Problemas:** 705 (C:2 | H:1 | M:503 | L:199)  
**Duracao da Analise:** 0.11s

**Resumo:** Found 705 issues: 44 code_quality issue(s), 140 code_smell issue(s), 502 complexity issue(s), 12 documentation issue(s), 2 infinite_loop issue(s), 1 performance issue(s), 4 style issue(s)

**Metricas:**
- Files Analyzed: 3
- Total Issues: 705
- With Fix Suggestions: 2



#### Principais Problemas


- **LOW** [code_smell] Magic number 8080.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 5)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 23)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 8080.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 25)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 30)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 41)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 51)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 60)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 5.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 65)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 73)
  - Sugestao: Consider defining this as a named constant
  


- **LOW** [code_smell] Magic number 50.0 found
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\test_api.py` (Line 79)
  - Sugestao: Consider defining this as a named constant
  



*...and 695 more issues*



---


### Static Analysis

**Status:** Aprovado  
**Problemas:** 9 (C:0 | H:0 | M:0 | L:9)  
**Duracao da Analise:** 0.12s

**Resumo:** Analyzed 10 files (1168 lines). Found 9 issues

**Metricas:**
- Total Files: 10
- Total Lines: 1168
- Total Classes: 0
- Total Functions: 0
- Avg Complexity: 0



#### Principais Problemas


- **LOW** [unused_code] Import 'Timeouts' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (Line 24)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'Settings' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (Line 22)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'JWTConfig' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py` (Line 23)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'timedelta' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (Line 7)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'RefreshToken' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (Line 17)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'Responsavel' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (Line 18)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'Crianca' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (Line 18)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'VinculoResponsavelCrianca' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (Line 18)
  - Sugestao: Remove unused imports to keep code clean
  


- **LOW** [unused_code] Import 'TipoVinculo' appears to be unused
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py` (Line 19)
  - Sugestao: Remove unused imports to keep code clean
  





---


### Security

**Status:** Falhou  
**Problemas:** 99 (C:6 | H:0 | M:0 | L:93)  
**Duracao da Analise:** 1.93s

**Resumo:** Scanned 0 files. ⚠️  6 secrets exposed

**Metricas:**
- Files Scanned: 0
- Secrets Found: 6
- Sql Injection Risks: 0
- Xss Risks: 0
- Command Injection Risks: 0



#### Principais Problemas


- **CRITICAL** [secrets] Hardcoded secret detected
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\setup.sh`
  - Sugestao: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
  


- **CRITICAL** [secrets] Hardcoded secret detected
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\terraform\terraform.tfvars.example`
  - Sugestao: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
  


- **CRITICAL** [secrets] Hardcoded password detected
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`
  - Sugestao: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
  


- **CRITICAL** [secrets] Hardcoded secret detected
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\constants.py`
  - Sugestao: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
  


- **CRITICAL** [secrets] Hardcoded password detected
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`
  - Sugestao: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
  


- **CRITICAL** [secrets] Hardcoded secret detected
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\app\config\settings.py`
  - Sugestao: Use environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
  


- **LOW** [validation] assert statements can be disabled with -O flag
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (Line 125)
  - Sugestao: Use proper exception handling for validation
  


- **LOW** [validation] assert statements can be disabled with -O flag
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (Line 127)
  - Sugestao: Use proper exception handling for validation
  


- **LOW** [validation] assert statements can be disabled with -O flag
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (Line 128)
  - Sugestao: Use proper exception handling for validation
  


- **LOW** [validation] assert statements can be disabled with -O flag
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py` (Line 145)
  - Sugestao: Use proper exception handling for validation
  



*...and 89 more issues*



---


### Performance

**Status:** Aprovado  
**Problemas:** 2 (C:0 | H:2 | M:0 | L:0)  
**Duracao da Analise:** 0.03s

**Resumo:** Analyzed 21 files

**Metricas:**
- Files Analyzed: 21
- Potential Bottlenecks: 0
- Resource Leak Risks: 0
- Inefficient Queries: 0



#### Principais Problemas


- **HIGH** [performance] setState() called inside build() method can cause infinite rebuild loops
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\login_screen.dart`
  - Sugestao: Move setState() calls to event handlers or use state management solutions like Provider, Bloc, or GetX
  


- **HIGH** [performance] setState() called inside build() method can cause infinite rebuild loops
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\mobile\van_escolar\lib\presentation\features\auth\register_screen.dart`
  - Sugestao: Move setState() calls to event handlers or use state management solutions like Provider, Bloc, or GetX
  





---


### Tests

**Status:** Aprovado  
**Problemas:** 14 (C:0 | H:1 | M:10 | L:3)  
**Duracao da Analise:** 2.16s

**Resumo:** Found 9 test file(s). 57 tests

**Metricas:**
- Test Files Found: 9
- Test Count: 57
- Coverage: 0
- Assertions Count: 127
- Mocks Count: 2



#### Principais Problemas


- **LOW** [test_quality] Test file seems too small (may be incomplete)
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\__init__.py`
  - Sugestao: Add more comprehensive tests
  


- **MEDIUM** [test_quality] Test 'test_engine' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_session' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_settings' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_login_invalid_credentials_raises_error' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_login_wrong_password_raises_error' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_services.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_engine' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_session' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_integration.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_settings' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`
  - Sugestao: Add assertions to verify expected behavior
  


- **MEDIUM** [test_quality] Test 'test_engine' has no assertions
  - Caminho: `C:\Users\Usuario\Documents\projetos\go\van-escolar\python\tests\test_api.py`
  - Sugestao: Add assertions to verify expected behavior
  



*...and 4 more issues*



---



## Recomendacoes


### P1 CRITICAL Enderecar problemas criticos de seguranca e estabilidade imediatamente

Encontrado 8 problema(s) critico(s) que podem levar a violacoes de seguranca ou falhas no sistema


### P2 HIGH Revisar e corrigir vulnerabilidades de seguranca

Analise de seguranca encontrou 99 problema(s)


### P3 MEDIUM Melhorar cobertura de testes

Cobertura atual e 0%. Almeje pelo menos 80%


### P3 MEDIUM Refatorar codigo para enderecar problemas de qualidade

Revisao de codigo encontrou 705 problema(s)


### P4 LOW Otimizar gargalos de desempenho

Analise de desempenho identificou 2 melhoria(s) potencial(ais)



---

## Lista Detalhada de Problemas



### Code Review Problemas

| Critico |  | Resumo | Caminho | Line |
|----------|----------|---------|------|------|
| low | code_smell | Magic number 8080.0 found... | \python\test_api.py | 5 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 23 |
| low | code_smell | Magic number 8080.0 found... | \python\test_api.py | 25 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 30 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 41 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 51 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 60 |
| low | code_smell | Magic number 5.0 found... | \python\test_api.py | 65 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 73 |
| low | code_smell | Magic number 50.0 found... | \python\test_api.py | 79 |
| low | code_smell | Magic number 8080.0 found... | \python\test_debug.py | 6 |
| low | code_smell | Magic number 50.0 found... | \python\test_debug.py | 31 |
| low | code_smell | Magic number 8080.0 found... | \python\test_debug.py | 33 |
| low | code_smell | Magic number 50.0 found... | \python\test_debug.py | 38 |
| low | code_smell | Magic number 50.0 found... | \python\test_debug.py | 49 |
| low | code_smell | Magic number 50.0 found... | \python\test_debug.py | 61 |
| low | code_smell | Magic number 50.0 found... | \python\test_debug.py | 66 |
| low | code_smell | Magic number 8080.0 found... | \python\test_full.py | 5 |
| low | code_smell | Magic number 60.0 found... | \python\test_full.py | 32 |
| low | code_smell | Magic number 60.0 found... | \python\test_full.py | 34 |
| low | code_smell | Magic number 8080.0 found... | \python\test_full.py | 40 |
| low | code_smell | Magic number 200.0 found... | \python\test_full.py | 41 |
| low | code_smell | Magic number 201.0 found... | \python\test_full.py | 50 |
| low | code_smell | Magic number 3.0 found... | \python\test_full.py | 53 |
| low | code_smell | Magic number 200.0 found... | \python\test_full.py | 58 |
| low | code_smell | Magic number 30.0 found... | \python\test_full.py | 61 |
| low | code_smell | Magic number 4.0 found... | \python\test_full.py | 65 |
| low | code_smell | Magic number 201.0 found... | \python\test_full.py | 73 |
| low | code_smell | Magic number 5.0 found... | \python\test_full.py | 76 |
| low | code_smell | Magic number 201.0 found... | \python\test_full.py | 83 |
| low | code_smell | Magic number 6.0 found... | \python\test_full.py | 88 |
| low | code_smell | Magic number 5.0 found... | \python\test_full.py | 91 |
| low | code_smell | Magic number 201.0 found... | \python\test_full.py | 95 |
| low | code_smell | Magic number 201.0 found... | \python\test_full.py | 96 |
| low | code_smell | Magic number 7.0 found... | \python\test_full.py | 99 |
| low | code_smell | Magic number 200.0 found... | \python\test_full.py | 101 |
| low | code_smell | Magic number 8.0 found... | \python\test_full.py | 105 |
| low | code_smell | Magic number 3.0 found... | \python\test_full.py | 107 |
| low | code_smell | Magic number 200.0 found... | \python\test_full.py | 110 |
| low | code_smell | Magic number 9.0 found... | \python\test_full.py | 113 |
| low | code_smell | Magic number 200.0 found... | \python\test_full.py | 115 |
| low | code_smell | Magic number 60.0 found... | \python\test_full.py | 118 |
| low | code_smell | Magic number 60.0 found... | \python\test_full.py | 120 |
| low | code_smell | Magic number 60.0 found... | \python\test_full.py | 128 |
| low | code_smell | Magic number 8080.0 found... | \python\app\main.py | 24 |
| low | code_smell | Magic number 8080.0 found... | \python\app\main.py | 27 |
| low | code_smell | Magic number 8080.0 found... | \python\app\main.py | 34 |
| low | code_smell | Magic number 200.0 found... | \python\tests\constants.py | 21 |
| low | code_smell | Magic number 201.0 found... | \python\tests\constants.py | 22 |
| low | code_smell | Magic number 202.0 found... | \python\tests\constants.py | 23 |
| low | code_smell | Magic number 204.0 found... | \python\tests\constants.py | 24 |
| low | code_smell | Magic number 301.0 found... | \python\tests\constants.py | 27 |
| low | code_smell | Magic number 302.0 found... | \python\tests\constants.py | 28 |
| low | code_smell | Magic number 303.0 found... | \python\tests\constants.py | 29 |
| low | code_smell | Magic number 304.0 found... | \python\tests\constants.py | 30 |
| low | code_smell | Magic number 400.0 found... | \python\tests\constants.py | 33 |
| low | code_smell | Magic number 401.0 found... | \python\tests\constants.py | 34 |
| low | code_smell | Magic number 403.0 found... | \python\tests\constants.py | 35 |
| low | code_smell | Magic number 404.0 found... | \python\tests\constants.py | 36 |
| low | code_smell | Magic number 405.0 found... | \python\tests\constants.py | 37 |
| low | code_smell | Magic number 409.0 found... | \python\tests\constants.py | 38 |
| low | code_smell | Magic number 422.0 found... | \python\tests\constants.py | 39 |
| low | code_smell | Magic number 429.0 found... | \python\tests\constants.py | 40 |
| low | code_smell | Magic number 500.0 found... | \python\tests\constants.py | 43 |
| low | code_smell | Magic number 502.0 found... | \python\tests\constants.py | 44 |
| low | code_smell | Magic number 503.0 found... | \python\tests\constants.py | 45 |
| low | code_smell | Magic number 504.0 found... | \python\tests\constants.py | 46 |
| low | code_smell | Magic number 5.0 found... | \python\tests\constants.py | 73 |
| low | code_smell | Magic number 16.0 found... | \python\tests\constants.py | 84 |
| low | code_smell | Magic number 15.0 found... | \python\tests\constants.py | 126 |
| low | code_smell | Magic number 7.0 found... | \python\tests\constants.py | 127 |
| low | code_smell | Magic number 8080.0 found... | \python\tests\constants.py | 139 |
| low | code_smell | Magic number 5.0 found... | \python\tests\constants.py | 154 |
| low | code_smell | Magic number 30.0 found... | \python\tests\constants.py | 155 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_api.py | 293 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_api.py | 294 |
| low | code_smell | Magic number 6.0 found... | \python\tests\test_api.py | 262 |
| low | code_smell | Magic number 7.0 found... | \python\tests\test_api.py | 283 |
| low | code_smell | Magic number 3.0 found... | \python\tests\test_api.py | 293 |
| medium | complexity | Function is too long (62 lines, max 50)... | \python\tests\test_integration.py | 110 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 136 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 137 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 138 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 139 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 158 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 159 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 200 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 201 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 212 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 213 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 223 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 224 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 257 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 258 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 259 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_integration.py | 260 |
| low | code_smell | Magic number 3.0 found... | \python\tests\test_integration.py | 158 |
| low | code_smell | Magic number 5.0 found... | \python\tests\test_integration.py | 357 |
| low | code_smell | Magic number 5.0 found... | \python\tests\test_integration.py | 358 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_services.py | 139 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_services.py | 140 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \python\tests\test_services.py | 141 |
| low | code_smell | Magic number 5.0 found... | \python\tests\test_services.py | 156 |
| low | code_smell | Magic number 2015.0 found... | \python\tests\test_services.py | 225 |
| low | code_smell | Magic number 2015.0 found... | \python\tests\test_services.py | 249 |
| low | code_smell | Magic number 2016.0 found... | \python\tests\test_services.py | 257 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\test_api.py | 5 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\test_api.py | 25 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\test_debug.py | 6 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\test_debug.py | 33 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\test_full.py | 5 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\test_full.py | 40 |
| low | code_quality | Magic number 200 - consider using a named constant... | \python\test_full.py | 41 |
| low | code_quality | Magic number 201 - consider using a named constant... | \python\test_full.py | 50 |
| low | code_quality | Magic number 200 - consider using a named constant... | \python\test_full.py | 58 |
| low | code_quality | Magic number 201 - consider using a named constant... | \python\test_full.py | 73 |
| low | code_quality | Magic number 201 - consider using a named constant... | \python\test_full.py | 83 |
| low | code_quality | Magic number 201 - consider using a named constant... | \python\test_full.py | 95 |
| low | code_quality | Magic number 201 - consider using a named constant... | \python\test_full.py | 96 |
| low | code_quality | Magic number 200 - consider using a named constant... | \python\test_full.py | 101 |
| low | code_quality | Magic number 200 - consider using a named constant... | \python\test_full.py | 110 |
| low | code_quality | Magic number 200 - consider using a named constant... | \python\test_full.py | 115 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\app\main.py | 24 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\app\main.py | 27 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\app\main.py | 34 |
| low | code_quality | Magic number 200 - consider using a named constant... | \python\tests\constants.py | 21 |
| low | code_quality | Magic number 201 - consider using a named constant... | \python\tests\constants.py | 22 |
| low | code_quality | Magic number 202 - consider using a named constant... | \python\tests\constants.py | 23 |
| low | code_quality | Magic number 204 - consider using a named constant... | \python\tests\constants.py | 24 |
| low | code_quality | Magic number 301 - consider using a named constant... | \python\tests\constants.py | 27 |
| low | code_quality | Magic number 302 - consider using a named constant... | \python\tests\constants.py | 28 |
| low | code_quality | Magic number 303 - consider using a named constant... | \python\tests\constants.py | 29 |
| low | code_quality | Magic number 304 - consider using a named constant... | \python\tests\constants.py | 30 |
| low | code_quality | Magic number 400 - consider using a named constant... | \python\tests\constants.py | 33 |
| low | code_quality | Magic number 401 - consider using a named constant... | \python\tests\constants.py | 34 |
| low | code_quality | Magic number 403 - consider using a named constant... | \python\tests\constants.py | 35 |
| low | code_quality | Magic number 404 - consider using a named constant... | \python\tests\constants.py | 36 |
| low | code_quality | Magic number 405 - consider using a named constant... | \python\tests\constants.py | 37 |
| low | code_quality | Magic number 409 - consider using a named constant... | \python\tests\constants.py | 38 |
| low | code_quality | Magic number 422 - consider using a named constant... | \python\tests\constants.py | 39 |
| low | code_quality | Magic number 429 - consider using a named constant... | \python\tests\constants.py | 40 |
| low | code_quality | Magic number 500 - consider using a named constant... | \python\tests\constants.py | 43 |
| low | code_quality | Magic number 502 - consider using a named constant... | \python\tests\constants.py | 44 |
| low | code_quality | Magic number 503 - consider using a named constant... | \python\tests\constants.py | 45 |
| low | code_quality | Magic number 504 - consider using a named constant... | \python\tests\constants.py | 46 |
| low | code_quality | Magic number 8080 - consider using a named constan... | \python\tests\constants.py | 139 |
| high | performance | Potential N+1 query pattern - database call inside... | \python\tests\test_integration.py | 354 |
| medium | code_quality | Function 'test_complete_responsavel_flow' is too l... | \python\tests\test_integration.py | 110 |
| low | code_quality | Magic number 2015 - consider using a named constan... | \python\tests\test_services.py | 225 |
| low | code_quality | Magic number 2015 - consider using a named constan... | \python\tests\test_services.py | 249 |
| low | code_quality | Magic number 2016 - consider using a named constan... | \python\tests\test_services.py | 257 |
| low | style | Line exceeds 120 characters (122 chars)... | \mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java | 21 |
| low | style | Line exceeds 120 characters (122 chars)... | \mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java | 26 |
| low | style | Line exceeds 120 characters (134 chars)... | \mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java | 31 |
| low | style | Line exceeds 120 characters (122 chars)... | \mobile\van_escolar\android\app\src\main\java\io\flutter\plugins\GeneratedPluginRegistrant.java | 36 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\lib\main.dart | 1 |
| low | documentation | Public classes without documentation comments (///... | \mobile\van_escolar\lib\main.dart | - |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 28 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 31 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 74 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 75 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 92 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 93 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 98 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 99 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 128 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\test\presentation\features\auth\login_screen_test.dart | 107 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 12 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 13 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 14 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 44 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 45 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 46 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 47 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 55 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 56 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 57 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 58 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 65 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 66 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 67 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 68 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 69 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 70 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 71 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 72 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 73 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 1 |
| low | code_smell | Magic number 401.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 18 |
| low | code_smell | Magic number 401.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 19 |
| low | code_smell | Magic number 401.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 21 |
| low | code_smell | Magic number 403.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 25 |
| low | code_smell | Magic number 403.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 26 |
| low | code_smell | Magic number 403.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 27 |
| low | code_smell | Magic number 429.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 31 |
| low | code_smell | Magic number 429.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 32 |
| low | code_smell | Magic number 429.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 33 |
| low | code_smell | Magic number 500.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 37 |
| low | code_smell | Magic number 500.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 38 |
| low | code_smell | Magic number 400.0 found... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | 70 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 11 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 12 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 13 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 22 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 23 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 24 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 33 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 34 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 35 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 36 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 37 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 38 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 39 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 40 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 41 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\test\core\widgets\loading_overlay_test.dart | 1 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 16 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 17 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 18 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 19 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 20 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 21 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 34 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 35 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 36 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 37 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 38 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 39 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 54 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 55 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 56 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 57 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 58 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 59 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 60 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 61 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 62 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 78 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 79 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 80 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 81 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 82 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 83 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 84 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 85 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 86 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 100 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 101 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 102 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 103 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 104 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 105 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 106 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 116 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 117 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 118 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 119 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 120 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 121 |
| low | code_smell | Possible duplicate code (2 identical lines)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 59 |
| low | code_smell | Possible duplicate code (2 identical lines)... | \mobile\van_escolar\test\core\widgets\loading_overlay_test_refactored.dart | 83 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 35 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 46 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 47 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 48 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 49 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 50 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 53 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 54 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 55 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 56 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 57 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 58 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 59 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 60 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 61 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 62 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 63 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 64 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 65 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 66 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 67 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 68 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 69 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 70 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 71 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 72 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 73 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 74 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 75 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 76 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 77 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 78 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 79 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 80 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 81 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 82 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 83 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 84 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 85 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 86 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 87 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 88 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 89 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 90 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 91 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 92 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 93 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 94 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 95 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 96 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 97 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 98 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 99 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 100 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 101 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 102 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 103 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 104 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 105 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 106 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 107 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 108 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 109 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 110 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 111 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 112 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 113 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 114 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 115 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 116 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 117 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 118 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 1 |
| low | documentation | Public classes without documentation comments (///... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | - |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 54 |
| low | code_smell | Magic number 40.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 60 |
| low | code_smell | Magic number 80.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 63 |
| low | code_smell | Magic number 32.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 66 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 78 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 99 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 101 |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 103 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 110 |
| low | code_smell | Possible duplicate code (3 identical lines)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | 114 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 68 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 69 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 95 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 96 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 97 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 98 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 99 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 100 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 101 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 102 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 103 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 104 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 105 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 106 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 107 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 108 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 109 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 110 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 120 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 121 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 130 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 131 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 132 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 133 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 134 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 135 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 136 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 147 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 148 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 158 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 159 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 160 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 161 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 162 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 163 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 164 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 165 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 166 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 167 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 168 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 169 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 170 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 171 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 172 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 173 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 174 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 175 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 176 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 177 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 187 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 188 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 189 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 190 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 191 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 192 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 201 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 202 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 84 |
| low | code_smell | Possible duplicate code (3 identical lines)... | \mobile\van_escolar\lib\presentation\features\auth\login_screen_refactored.dart | 106 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 40 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 41 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 42 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 43 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 44 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 45 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 46 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 48 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 49 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 50 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 51 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 52 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 53 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 54 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 56 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 57 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 58 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 59 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 60 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 61 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 62 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 63 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 68 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 69 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 70 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 74 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 75 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 76 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 77 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 78 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 79 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 96 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 97 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 98 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 99 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 100 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 103 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 104 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 105 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 106 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 107 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 108 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 109 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 110 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 111 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 112 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 113 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 114 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 115 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 116 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 117 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 118 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 119 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 120 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 121 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 122 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 123 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 124 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 125 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 126 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 127 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 128 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 129 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 130 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 131 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 132 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 133 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 134 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 135 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 136 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 137 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 138 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 139 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 140 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 141 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 142 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 143 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 144 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 145 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 146 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 147 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 148 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 149 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 150 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 151 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 152 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 153 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 154 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 155 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 156 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 157 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 158 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 159 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 160 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 161 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 162 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 163 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 164 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 165 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 166 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 167 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 168 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 169 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 170 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 171 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 172 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 173 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 174 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 175 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 176 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 177 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 178 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 179 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 180 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 181 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 182 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 183 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 184 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 185 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 186 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 187 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 188 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 189 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 190 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 191 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 192 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 193 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 194 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 195 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 196 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 197 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 198 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 199 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 200 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 201 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 202 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 203 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 204 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 205 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 206 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 207 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 208 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 209 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 210 |
| medium | complexity | Deep nesting detected (depth: 14, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 211 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 212 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 213 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 214 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 215 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 216 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 217 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 218 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 219 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 220 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 221 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 222 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 223 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 224 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 225 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 226 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 227 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 228 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 229 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 230 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 231 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 232 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 233 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 234 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 235 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 236 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 237 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 238 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 239 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 240 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 241 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 1 |
| low | documentation | Public classes without documentation comments (///... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | - |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 104 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 120 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 132 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 144 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 157 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 170 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 175 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 191 |
| low | code_smell | Magic number 6.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 193 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 195 |
| low | code_smell | Magic number 32.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 226 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 233 |
| low | code_smell | Possible duplicate code (3 identical lines)... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | 237 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 12 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 13 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 14 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 15 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 16 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 19 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 20 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 21 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 22 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 23 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 24 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 25 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 26 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 27 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 28 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 29 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 30 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 31 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 32 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 33 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 34 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 35 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 36 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 37 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 38 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 39 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 40 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 41 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 42 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 43 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 44 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 45 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 46 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 47 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 48 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 71 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 72 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 73 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 74 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 75 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 76 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 77 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 78 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 79 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 80 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 81 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 82 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 83 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 84 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 85 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 86 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 87 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 88 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 89 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 90 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 91 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 92 |
| medium | complexity | Deep nesting detected (depth: 13, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 93 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 94 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 95 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 96 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 97 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 98 |
| medium | complexity | Deep nesting detected (depth: 12, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 99 |
| medium | complexity | Deep nesting detected (depth: 11, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 100 |
| medium | complexity | Deep nesting detected (depth: 10, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 101 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 102 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 103 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 104 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 105 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 106 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 107 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 1 |
| low | documentation | Public classes without documentation comments (///... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | - |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 19 |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 23 |
| low | code_smell | Magic number 48.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 28 |
| low | code_smell | Magic number 16.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 72 |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 74 |
| low | code_smell | Magic number 12.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 78 |
| low | code_smell | Magic number 32.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 83 |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 85 |
| low | code_smell | Magic number 18.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 94 |
| low | code_smell | Magic number 4.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 96 |
| low | code_smell | Magic number 20.0 found... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 104 |
| low | code_smell | Possible duplicate code (2 identical lines)... | \mobile\van_escolar\lib\presentation\features\auth\role_selection_screen.dart | 105 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 13 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 14 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 15 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 16 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 17 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 18 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 19 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 20 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 21 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 22 |
| medium | complexity | Deep nesting detected (depth: 9, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 23 |
| medium | complexity | Deep nesting detected (depth: 8, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 24 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 25 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 26 |
| medium | complexity | Deep nesting detected (depth: 7, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 27 |
| medium | complexity | Deep nesting detected (depth: 6, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 28 |
| medium | complexity | Deep nesting detected (depth: 5, max: 4)... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 29 |
| low | documentation | Missing library directive or file documentation... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 1 |
| low | documentation | Public classes without documentation comments (///... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | - |
| low | code_smell | Magic number 80.0 found... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 16 |
| low | code_smell | Magic number 24.0 found... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 17 |
| low | code_smell | Magic number 32.0 found... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 21 |
| low | code_smell | Magic number 48.0 found... | \mobile\van_escolar\lib\presentation\features\auth\splash_screen.dart | 26 |
| critical | infinite_loop | setState() in build() method - causes infinite reb... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | - |
| critical | infinite_loop | setState() in build() method - causes infinite reb... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | - |





### Static Analysis Problemas

| Critico |  | Resumo | Caminho | Line |
|----------|----------|---------|------|------|
| low | unused_code | Import 'Timeouts' appears to be unused... | \python\tests\test_api.py | 24 |
| low | unused_code | Import 'Settings' appears to be unused... | \python\tests\test_integration.py | 22 |
| low | unused_code | Import 'JWTConfig' appears to be unused... | \python\tests\test_integration.py | 23 |
| low | unused_code | Import 'timedelta' appears to be unused... | \python\tests\test_services.py | 7 |
| low | unused_code | Import 'RefreshToken' appears to be unused... | \python\tests\test_services.py | 17 |
| low | unused_code | Import 'Responsavel' appears to be unused... | \python\tests\test_services.py | 18 |
| low | unused_code | Import 'Crianca' appears to be unused... | \python\tests\test_services.py | 18 |
| low | unused_code | Import 'VinculoResponsavelCrianca' appears to be u... | \python\tests\test_services.py | 18 |
| low | unused_code | Import 'TipoVinculo' appears to be unused... | \python\tests\test_services.py | 19 |





### Security Problemas

| Critico |  | Resumo | Caminho | Line |
|----------|----------|---------|------|------|
| critical | secrets | Hardcoded secret detected... | \terraform\setup.sh | - |
| critical | secrets | Hardcoded secret detected... | \terraform\terraform.tfvars.example | - |
| critical | secrets | Hardcoded password detected... | \python\tests\constants.py | - |
| critical | secrets | Hardcoded secret detected... | \python\tests\constants.py | - |
| critical | secrets | Hardcoded password detected... | \python\app\config\settings.py | - |
| critical | secrets | Hardcoded secret detected... | \python\app\config\settings.py | - |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 125 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 127 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 128 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 145 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 147 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 148 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 159 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 169 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 186 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 202 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 204 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 205 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 206 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 207 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 215 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 220 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 222 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 223 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 224 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 247 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 249 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 250 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 251 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 269 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 271 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 272 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 297 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 327 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 340 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 353 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 384 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 386 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 387 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 405 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_api.py | 406 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 118 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 126 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 143 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 151 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 152 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 163 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 170 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 182 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 189 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 205 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 206 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 217 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 228 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 239 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 246 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 264 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 272 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 285 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 291 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 328 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 346 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 347 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_integration.py | 361 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 107 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 108 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 109 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 110 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 111 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 122 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 123 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 156 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 159 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 160 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 161 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 162 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 163 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 164 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 165 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 206 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 207 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 208 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 209 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 230 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 231 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 232 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 233 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 265 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 266 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 290 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 291 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 310 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 311 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 330 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 331 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 359 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 360 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 387 |
| low | validation | assert statements can be disabled with -O flag... | \python\tests\test_services.py | 388 |





### Performance Problemas

| Critico |  | Resumo | Caminho | Line |
|----------|----------|---------|------|------|
| high | performance | setState() called inside build() method can cause ... | \mobile\van_escolar\lib\presentation\features\auth\login_screen.dart | - |
| high | performance | setState() called inside build() method can cause ... | \mobile\van_escolar\lib\presentation\features\auth\register_screen.dart | - |





### Tests Problemas

| Critico |  | Resumo | Caminho | Line |
|----------|----------|---------|------|------|
| low | test_quality | Test file seems too small (may be incomplete)... | \python\tests\__init__.py | - |
| medium | test_quality | Test 'test_engine' has no assertions... | \python\tests\test_services.py | - |
| medium | test_quality | Test 'test_session' has no assertions... | \python\tests\test_services.py | - |
| medium | test_quality | Test 'test_settings' has no assertions... | \python\tests\test_services.py | - |
| medium | test_quality | Test 'test_login_invalid_credentials_raises_error'... | \python\tests\test_services.py | - |
| medium | test_quality | Test 'test_login_wrong_password_raises_error' has ... | \python\tests\test_services.py | - |
| medium | test_quality | Test 'test_engine' has no assertions... | \python\tests\test_integration.py | - |
| medium | test_quality | Test 'test_session' has no assertions... | \python\tests\test_integration.py | - |
| medium | test_quality | Test 'test_settings' has no assertions... | \python\tests\test_api.py | - |
| medium | test_quality | Test 'test_engine' has no assertions... | \python\tests\test_api.py | - |
| medium | test_quality | Test 'test_session' has no assertions... | \python\tests\test_api.py | - |
| low | test_quality | Multiple magic numbers found in tests... | \python\tests\constants.py | - |
| high | coverage | No test files found for java code... |  | - |
| low | test_quality | Multiple magic numbers found in tests... | \mobile\van_escolar\test\core\errors\error_handler_test.dart | - |





---

## Sobre Este Relatorio

Gerado por Enterprise QA Platform v1.0.0

Este relatorio fornece uma analise automatizada de qualidade de codigo, seguranca e desempenho. Os resultados devem ser revisados por desenvolvedores qualificados e profissionais de seguranca.

**Nota: Nem todos os problemas relatados podem ser problemas reais. Use seu julgamento e contexto ao avaliar as descobertas.**

---
*Report generated on 2026-03-02T10:58:10.441055*