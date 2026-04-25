import os

from dotenv import load_dotenv


load_dotenv()

DATAJUD_API_KEY = os.getenv("DATAJUD_API_KEY", "")
DATAJUD_BASE_URL = os.getenv("DATAJUD_BASE_URL", "https://api-publica.datajud.cnj.jus.br")
DATAJUD_ALIAS = os.getenv("DATAJUD_ALIAS", "")

DB_PATH = os.getenv("DB_PATH", "radar.db")
