import pytest
from pydantic import ValidationError

from app.dtos.hotel_dto import HotelCreateDTO, HotelUpdateDTO


def _datos_validos():
    return {
        "nombre": "Hotel Central",
        "direccion": "Calle 10 # 5-20",
        "ciudad": "Miami",
        "telefono": "+13051234567",
        "correo": "reservas@hotelcentral.com",
        "categoria": "4 estrellas",
    }


def test_hotel_create_dto_acepta_datos_validos():
    dto = HotelCreateDTO(**_datos_validos())
    assert dto.nombre == "Hotel Central"


def test_hotel_create_dto_rechaza_correo_invalido():
    datos = _datos_validos()
    datos["correo"] = "no-es-un-correo"

    with pytest.raises(ValidationError):
        HotelCreateDTO(**datos)


def test_hotel_create_dto_rechaza_categoria_invalida():
    datos = _datos_validos()
    datos["categoria"] = "excelente"

    with pytest.raises(ValidationError):
        HotelCreateDTO(**datos)


def test_hotel_create_dto_rechaza_telefono_con_letras():
    datos = _datos_validos()
    datos["telefono"] = "abc123"

    with pytest.raises(ValidationError):
        HotelCreateDTO(**datos)


def test_hotel_create_dto_rechaza_campos_obligatorios_faltantes():
    with pytest.raises(ValidationError):
        HotelCreateDTO(nombre="Hotel Central")


def test_hotel_update_dto_permite_todo_opcional():
    dto = HotelUpdateDTO()
    assert dto.correo is None
