import requests

API = "http://localhost:8080"

nomes = ["Usuario Descartavel", "Asta", "Yuno", "Noelle", "Magna"]

for i, nome in enumerate(nomes, start=1):
    cliente = {
        "name": nome,
        "account": {"number": f"{100+i}-{i}", "agency": "0001", "balance": 1000.0 * i, "limit": 500.0},
        "card": {"number": f"xxxx xxxx xxxx {1000+i}", "limit": 1000.0},
        "features": [],
        "news": [],
    }
    resposta = requests.post(f"{API}/users", json=cliente)
    print(resposta.status_code, nome)