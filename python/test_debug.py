"""Script de teste com debug."""
import urllib.request
import json
import traceback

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
        print(f"HTTP Error {e.code}: {error_body}")
        return e.code, error_body.decode() if error_body else str(e)
    except Exception as ex:
        print(f"Exception: {ex}")
        traceback.print_exc()
        return None, str(ex)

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
    "email": "responsavel2@teste.com",
    "senha": "senha123",
    "tipo_usuario": "RESPONSAVEL"
})
print(f"Status: {status}")
print(f"Response: {resp}")

# 3. Login
print("\n" + "=" * 50)
print("3. Login")
status, resp = make_request("POST", f"{BASE_URL}/auth/login", {
    "email": "responsavel2@teste.com",
    "senha": "senha123"
})
print(f"Status: {status}")
token = ""
usuario_id = ""
if isinstance(resp, dict):
    token = resp.get("token", "")
    usuario_id = resp.get("usuario_id", "")
    print(f"Token: {token[:50] if token else 'N/A'}...")
    print(f"Usuario ID: {usuario_id}")
else:
    print(f"Response: {resp}")

print("\n" + "=" * 50)
print("Testes concluidos!")
