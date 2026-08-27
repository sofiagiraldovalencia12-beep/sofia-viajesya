from app.config.database import DatabaseConnection


def test_singleton_retorna_misma_instancia():
    instancia1 = DatabaseConnection()
    instancia2 = DatabaseConnection()

    assert instancia1 is instancia2
    assert instancia1.engine is instancia2.engine
