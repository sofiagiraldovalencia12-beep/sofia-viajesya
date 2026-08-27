from unittest.mock import Mock

import pytest
from fastapi import HTTPException

from app.services.hotel_service import HotelService


def test_obtener_todos_retorna_lista_del_repositorio():
    repo = Mock()
    repo.obtener_todos.return_value = [Mock(), Mock()]
    service = HotelService(repo)

    resultado = service.obtener_todos()

    assert len(resultado) == 2


def test_obtener_por_nombre_retorna_hotel_si_existe():
    repo = Mock()
    hotel_mock = Mock()
    repo.obtener_por_nombre.return_value = hotel_mock
    service = HotelService(repo)

    resultado = service.obtener_por_nombre("Hotel Central")

    assert resultado is hotel_mock


def test_obtener_por_nombre_lanza_404_si_no_existe():
    repo = Mock()
    repo.obtener_por_nombre.return_value = None
    service = HotelService(repo)

    with pytest.raises(HTTPException) as exc:
        service.obtener_por_nombre("Hotel Fantasma")

    assert exc.value.status_code == 404


def test_crear_hotel_exitoso():
    repo = Mock()
    repo.obtener_por_nombre.return_value = None
    repo.crear.return_value = Mock()
    service = HotelService(repo)
    dto = Mock(nombre="Hotel Central")

    resultado = service.crear(dto)

    repo.crear.assert_called_once_with(dto)
    assert resultado is repo.crear.return_value


def test_crear_hotel_duplicado_lanza_409():
    repo = Mock()
    repo.obtener_por_nombre.return_value = Mock()
    service = HotelService(repo)
    dto = Mock(nombre="Hotel Central")

    with pytest.raises(HTTPException) as exc:
        service.crear(dto)

    assert exc.value.status_code == 409
    repo.crear.assert_not_called()


def test_actualizar_hotel_exitoso():
    repo = Mock()
    repo.actualizar.return_value = Mock()
    service = HotelService(repo)

    resultado = service.actualizar("Hotel Central", Mock())

    assert resultado is repo.actualizar.return_value


def test_actualizar_hotel_inexistente_lanza_404():
    repo = Mock()
    repo.actualizar.return_value = None
    service = HotelService(repo)

    with pytest.raises(HTTPException) as exc:
        service.actualizar("Hotel Fantasma", Mock())

    assert exc.value.status_code == 404
