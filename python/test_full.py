"""Teste completo de todos os endpoints da API."""
import urllib.request
import json

BASE_URL = "http://localhost:8080/api"

def make_request(method, url, data=None, headers=None):
    """Faz requisição HTTP."""
    if headers is None:
        headers = {}
    if data:
        data = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        r = urllib.request.urlopen(req, timeout=10)
        content = r.read()
        return r.status, json.loads(content) if content else {}
    except urllib.error.HTTPError as e:
        error_body = e.read()
        return e.code, error_body.decode() if error_body else str(e)
    except Exception as ex:
        return None, str(ex)

def print_test(name, status, expected_status):
    """Imprime resultado do teste."""
    ok = "[OK]" if status == expected_status else "[FAIL]"
    print(f"{ok} {name}: Status {status} (esperado {expected_status})")
    return status == expected_status

print("=" * 60)
print("TESTE COMPLETO DA API VAN ESCOLAR - PYTHON/FASTAPI")
print("=" * 60)

results = []

# 1. Health Check
print("\n[1] Health Check")
status, _ = make_request("GET", "http://localhost:8080/health")
results.append(print_test("Health Check", status, 200))

# 2. Registro de Responsavel
print("\n[2] Autenticação - Registro")
status, resp = make_request("POST", f"{BASE_URL}/auth/register", {
    "email": "resp.teste@email.com",
    "senha": "senha123",
    "tipo_usuario": "RESPONSAVEL"
})
results.append(print_test("Registro Responsavel", status, 201))

# 3. Login
print("\n[3] Autenticação - Login")
status, resp = make_request("POST", f"{BASE_URL}/auth/login", {
    "email": "resp.teste@email.com",
    "senha": "senha123"
})
results.append(print_test("Login", status, 200))
token = resp.get("token") if isinstance(resp, dict) else None
usuario_id = resp.get("usuario_id") if isinstance(resp, dict) else None
print(f"   Token: {token[:30]}..." if token else "   Sem token")
print(f"   Usuario ID: {usuario_id}" if usuario_id else "   Sem usuario_id")

# 4. Registro de Motorista
print("\n[4] Autenticação - Registro Motorista")
status, resp = make_request("POST", f"{BASE_URL}/auth/register/motorista", {
    "email": "motorista.teste@email.com",
    "nome": "Motorista Teste",
    "telefone": "11999999999",
    "cpf": "12345678900",
    "cnh": "1234567890"
})
results.append(print_test("Registro Motorista", status, 201))

# 5. Registro de Empresa
print("\n[5] Autenticação - Registro Empresa")
status, resp = make_request("POST", f"{BASE_URL}/auth/register/empresa", {
    "email": "empresa.teste@email.com",
    "nome": "Empresa Teste",
    "telefone": "11999999998",
    "cnpj": "12345678000199"
})
results.append(print_test("Registro Empresa", status, 201))

headers = {"Authorization": f"Bearer {token}"} if token else {}

# 6. Cadastrar Crianca
print("\n[6] Responsavel - Cadastrar Crianca")
status, resp = make_request("POST", f"{BASE_URL}/responsaveis/{usuario_id}/criancas", {
    "nome": "Crianca Teste",
    "data_nascimento": "2015-05-15",
    "escola": "Escola Teste",
    "serie": "5o Ano"
}, headers)
results.append(print_test("Cadastrar Crianca", status, 201))
crianca_id = resp.get("id") if isinstance(resp, dict) and status == 201 else None

# 7. Listar Criancas
print("\n[7] Responsavel - Listar Criancas")
status, resp = make_request("GET", f"{BASE_URL}/responsaveis/{usuario_id}/criancas", headers=headers)
results.append(print_test("Listar Criancas", status, 200))
print(f"   Total: {len(resp)} crianca(s)" if isinstance(resp, list) else "")

# 8. Cancelar Dia
print("\n[8] Responsavel - Cancelar Dia")
status, resp = make_request("POST", f"{BASE_URL}/responsaveis/{usuario_id}/criancas/{crianca_id}/cancelar-dia", {
    "data": "2026-03-02",
    "motorista_id": "motorista-teste-id"
}, headers)
results.append(print_test("Cancelar Dia", status, 200))

# 9. Get Me
print("\n[9] Autenticação - Get Me")
status, resp = make_request("GET", f"{BASE_URL}/auth/me", headers=headers)
results.append(print_test("Get Me", status, 200))

# Resumo
print("\n" + "=" * 60)
print("RESUMO")
print("=" * 60)
passed = sum(results)
total = len(results)
print(f"Testes aprovados: {passed}/{total}")
if passed == total:
    print("[SUCCESS] Todos os testes passaram!")
else:
    print(f"[WARNING] {total - passed} teste(s) falharam")
print("=" * 60)
