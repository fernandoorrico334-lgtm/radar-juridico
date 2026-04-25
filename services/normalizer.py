def classificar_area(texto):
    t = (texto or "").lower()

    if "busca" in t or "financiamento" in t:
        return "Bancário"
    if "custódia" in t or "flagrante" in t:
        return "Criminal"
    if "execução" in t or "cobrança" in t:
        return "Cível"
    if "trabalhista" in t:
        return "Trabalhista"
    if "negativ" in t:
        return "Consumidor"

    return "Outros"


def detectar_urgencia(texto):
    t = (texto or "").lower()
    return 1 if "urgência" in t or "liminar" in t else 0


def normalizar_hits(data, tribunal):
    hits = data.get("hits", {}).get("hits", [])
    saida = []

    for item in hits:
        src = item.get("_source", {})

        classe = str(src.get("classe", ""))
        assunto = str(src.get("assunto", ""))
        orgao = str(src.get("orgaoJulgador", ""))
        cidade = str(src.get("municipio", ""))
        data_evento = str(src.get("dataHoraUltimaAtualizacao", ""))

        texto = f"{classe} {assunto}"

        saida.append({
            "data_evento": data_evento,
            "tribunal": tribunal,
            "numero_processo": str(src.get("numeroProcesso", "")),
            "classe": classe,
            "assunto": assunto,
            "area": classificar_area(texto),
            "cidade": cidade,
            "orgao_julgador": orgao,
            "urgencia": detectar_urgencia(texto),
            "fonte": "DATAJUD"
        })

    return saida