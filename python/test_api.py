"""Script de teste da API."""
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
        r = urllib.request.urlopen(req)
        return r.status, json.loads(r.read()) if r.read else {}
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode() if e.read else str(e)

# 1. Health check
print("=" * 50)
print("1. Health Check")
status, resp = make_request("GET", "http://localhost:8080/health")
print(f"Status: {status}")
print(f"Response: {resp}")

# 2. Registro
print("\n" + "=" * 50)
print("2. Registro de Responsavel")
status, resp = make_request("POST", f"{BASE_URL}/auth/register", {
    "email": "responsavel@teste.com",
    "senha": "senha123",
    "tipo_usuario": "RESPONSAVEL"
})
print(f"Status: {status}")
print(f"Response: {resp}")

# 3. Login
print("\n" + "=" * 50)
print("3. Login")
status, resp = make_request("POST", f"{BASE_URL}/auth/login", {
    "email": "responsavel@teste.com",
    "senha": "senha123"
})
print(f"Status: {status}")
if isinstance(resp, dict):
    token = resp.get("token", "")
    usuario_id = resp.get("usuario_id", "")
    print(f"Token: {token[:50]}...")
    print(f"Usuario ID: {usuario_id}")
else:
    token = ""
    usuario_id = ""
    print(f"Response: {resp}")

# 4. Cadastrar Crianca (se login succeeded)
if token and usuario_id:
    print("\n" + "=" * 50)
    print("4. Cadastrar Crianca")
    headers = {"Authorization": f"Bearer {token}"}
    status, resp = make_request("POST", f"{BASE_URL}/responsaveis/{usuario_id}/criancas", {
        "nome": "Crianca Teste",
        "data_nascimento": "2015-05-15",
        "escola": "Escola Teste",
        "serie": "5o Ano"
    }, headers)
    print(f"Status: {status}")
    print(f"Response: {resp}")
    
    # 5. Listar Criancas
    print("\n" + "=" * 50)
    print("5. Listar Criancas")
    status, resp = make_request("GET", f"{BASE_URL}/responsaveis/{usuario_id}/criancas", headers=headers)
    print(f"Status: {status}")
    print(f"Response: {resp}")

print("\n" + "=" * 50)
print("Testes concluidos!")
