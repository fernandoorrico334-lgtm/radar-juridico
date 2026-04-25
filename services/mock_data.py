import random
from datetime import datetime, timedelta

def gerar_dados_mock(qtd=50):
    areas = ["Bancário", "Cível", "Consumidor", "Criminal", "Trabalhista"]
    cidades = ["Goiânia", "Anápolis"]

    registros = []

    for _ in range(qtd):
        area = random.choice(areas)

        registros.append({
            "data_evento": str(datetime.now() - timedelta(days=random.randint(0, 7))),
            "tribunal": "TJGO",
            "numero_processo": str(random.randint(100000, 999999)),
            "classe": "Processo",
            "assunto": area,
            "area": area,
            "cidade": random.choice(cidades),
            "orgao_julgador": "Vara",
            "urgencia": random.choice([0, 1]),
            "fonte": "MOCK"
        })

    return registros