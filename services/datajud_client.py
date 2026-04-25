import requests
from config import DATAJUD_API_KEY, DATAJUD_BASE_URL


def buscar_processos(alias, payload):
    url = f"{DATAJUD_BASE_URL}/{alias}/_search"

    headers = {
        "Authorization": f"APIKey {DATAJUD_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)

        if response.status_code != 200:
            print("Erro API:", response.status_code)
            print(response.text)
            return {}

        return response.json()

    except Exception as e:
        print("Erro conexão:", e)
        return {}