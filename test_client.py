import json
import urllib.request

BASE_URL = "http://localhost:8000"

def post(endpoint, dados):
    req = urllib.request.Request(
        f"{BASE_URL}{endpoint}",
        data=json.dumps(dados).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())

print(post("/soma", {"a": 10, "b": 5}))
print(post("/subtracao", {"a": 10, "b": 3}))
print(post("/multiplicacao", {"a": 4, "b": 5}))
print(post("/divisao", {"a": 10, "b": 2}))
