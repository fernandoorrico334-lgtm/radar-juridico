# Radar Juridico

Dashboard em Streamlit para monitorar processos e ocorrencias juridicas usando dados do DataJud.

## Funcionalidades

- Consulta a API publica do DataJud com chave configurada por ambiente.
- Normalizacao de registros juridicos.
- Persistencia local em SQLite para analise rapida.
- Painel Streamlit com filtros e indicadores.

## Tecnologias

- Python
- Streamlit
- SQLAlchemy
- Pandas
- DataJud CNJ

## Como rodar

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Preencha `DATAJUD_API_KEY` no `.env`.

```bash
python ingest_datajud.py
streamlit run app.py
```

## Observacao

A chave real, banco SQLite e CSVs locais foram removidos da versao publica.
