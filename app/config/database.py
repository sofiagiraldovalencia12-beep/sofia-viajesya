from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config.settings import DATABASE_URL

Base = declarative_base()


class DatabaseConnection:
    """
    Patrón Singleton (creacional).

    Garantiza que exista una única instancia del engine/pool de conexión
    a PostgreSQL durante toda la vida de la aplicación, sin importar
    cuántas veces se instancie esta clase.
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        self.engine = create_engine(
            DATABASE_URL,
            pool_pre_ping=True,
            echo=False,
        )
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine,
        )

    def get_session(self):
        return self.SessionLocal()


# Instancia única compartida por toda la aplicación
db_connection = DatabaseConnection()


def get_db():
    """Dependencia de FastAPI: entrega una sesión y la cierra al terminar."""
    db = db_connection.get_session()
    try:
        yield db
    finally:
        db.close()
