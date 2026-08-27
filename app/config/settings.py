import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise RuntimeError(
        "La variable de entorno DATABASE_URL no está configurada. "
        "Revisa tu archivo .env (usa .env.example como referencia)."
    )
