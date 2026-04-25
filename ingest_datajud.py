from db import init_db, inserir_ocorrencias, limpar_ocorrencias
from services.datajud_client import buscar_processos
from services.normalizer import normalizar_hits
from services.mock_data import gerar_dados_mock
from datetime import datetime


def main():
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Iniciando atualização...")

    init_db()

    alias = "tjsp"

    payload = {
        "size": 50,
        "query": {
            "match_all": {}
        }
    }

    resultado = buscar_processos(alias, payload)

    if not resultado:
        print("API indisponível ou sem autorização. Usando dados mock.")
        registros = gerar_dados_mock(50)
    else:
        registros = normalizar_hits(resultado, alias.upper())

    limpar_ocorrencias()
    inserir_ocorrencias(registros)

    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Atualização concluída. {len(registros)} registros inseridos.")


if __name__ == "__main__":
    main()