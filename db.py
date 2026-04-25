from sqlalchemy import create_engine, text
from config import DB_PATH

engine = create_engine(f"sqlite:///{DB_PATH}", future=True)


def init_db():
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS ocorrencias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data_evento TEXT,
                tribunal TEXT,
                numero_processo TEXT,
                classe TEXT,
                assunto TEXT,
                area TEXT,
                cidade TEXT,
                orgao_julgador TEXT,
                urgencia INTEGER,
                fonte TEXT
            )
        """))


def limpar_ocorrencias():
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM ocorrencias"))


def inserir_ocorrencias(registros):
    if not registros:
        return

    with engine.begin() as conn:
        for r in registros:
            conn.execute(text("""
                INSERT INTO ocorrencias (
                    data_evento, tribunal, numero_processo, classe, assunto,
                    area, cidade, orgao_julgador, urgencia, fonte
                ) VALUES (
                    :data_evento, :tribunal, :numero_processo, :classe, :assunto,
                    :area, :cidade, :orgao_julgador, :urgencia, :fonte
                )
            """), r)