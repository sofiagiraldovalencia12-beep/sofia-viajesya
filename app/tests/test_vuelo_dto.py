from datetime import datetime

import pytest
from pydantic import ValidationError

from app.dtos.vuelo_dto import VueloCreateDTO, VueloUpdateDTO


def _datos_validos():
    return {
        "numero_vuelo": "AA123",
        "origen": "Bogotá",
        "destino": "Miami",
        "fecha_hora_salida": datetime(2026, 6, 1, 8, 0),
        "fecha_hora_llegada": datetime(2026, 6, 1, 14, 0),
        "capacidad": 180,
        "estado": "activo",
    }


def test_vuelo_create_dto_acepta_datos_validos():
    dto = VueloCreateDTO(**_datos_validos())
    assert dto.numero_vuelo == "AA123"
    assert dto.capacidad == 180


def test_vuelo_create_dto_rechaza_llegada_antes_de_salida():
    datos = _datos_validos()
    datos["fecha_hora_llegada"] = datetime(2026, 6, 1, 6, 0)

    with pytest.raises(ValidationError):
        VueloCreateDTO(**datos)


def test_vuelo_create_dto_rechaza_destino_igual_a_origen():
    datos = _datos_validos()
    datos["destino"] = "Bogotá"

    with pytest.raises(ValidationError):
        VueloCreateDTO(**datos)


def test_vuelo_create_dto_rechaza_capacidad_cero_o_negativa():
    datos = _datos_validos()
    datos["capacidad"] = 0

    with pytest.raises(ValidationError):
        VueloCreateDTO(**datos)


def test_vuelo_create_dto_rechaza_campos_obligatorios_faltantes():
    with pytest.raises(ValidationError):
        VueloCreateDTO(numero_vuelo="AA123")


def test_vuelo_update_dto_permite_campos_opcionales_vacios():
    dto = VueloUpdateDTO()
    assert dto.origen is None
    assert dto.capacidad is None


def test_vuelo_update_dto_rechaza_capacidad_invalida_si_se_envia():
    with pytest.raises(ValidationError):
        VueloUpdateDTO(capacidad=-5)
