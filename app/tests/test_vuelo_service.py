from unittest.mock import Mock

import pytest
from fastapi import HTTPException

from app.services.vuelo_service import VueloService


def test_obtener_todos_retorna_lista_del_repositorio():
    repo = Mock()
    repo.obtener_todos.return_value = [Mock(), Mock()]
    service = VueloService(repo)

    resultado = service.obtener_todos()

    assert len(resultado) == 2
    repo.obtener_todos.assert_called_once()


def test_obtener_por_numero_retorna_vuelo_si_existe():
    repo = Mock()
    vuelo_mock = Mock()
    repo.obtener_por_numero.return_value = vuelo_mock
    service = VueloService(repo)

    resultado = service.obtener_por_numero("AA123")

    assert resultado is vuelo_mock


def test_obtener_por_numero_lanza_404_si_no_existe():
    repo = Mock()
    repo.obtener_por_numero.return_value = None
    service = VueloService(repo)

    with pytest.raises(HTTPException) as exc:
        service.obtener_por_numero("AA999")

    assert exc.value.status_code == 404


def test_crear_vuelo_exitoso():
    repo = Mock()
    repo.obtener_por_numero.return_value = None
    repo.crear.return_value = Mock()
    service = VueloService(repo)
    dto = Mock(numero_vuelo="AA123")

    resultado = service.crear(dto)

    repo.crear.assert_called_once_with(dto)
    assert resultado is repo.crear.return_value


def test_crear_vuelo_duplicado_lanza_409():
    repo = Mock()
    repo.obtener_por_numero.return_value = Mock()  # ya existe un vuelo con ese numero
    service = VueloService(repo)
    dto = Mock(numero_vuelo="AA123")

    with pytest.raises(HTTPException) as exc:
        service.crear(dto)

    assert exc.value.status_code == 409
    repo.crear.assert_not_called()


def test_actualizar_vuelo_exitoso():
    repo = Mock()
    repo.actualizar.return_value = Mock()
    service = VueloService(repo)

    resultado = service.actualizar("AA123", Mock())

    assert resultado is repo.actualizar.return_value


def test_actualizar_vuelo_inexistente_lanza_404():
    repo = Mock()
    repo.actualizar.return_value = None
    service = VueloService(repo)

    with pytest.raises(HTTPException) as exc:
        service.actualizar("AA999", Mock())

    assert exc.value.status_code == 404
