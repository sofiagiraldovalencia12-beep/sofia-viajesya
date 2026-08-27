from datetime import date

import pytest
from pydantic import ValidationError

from app.dtos.reserva_dto import ReservaCreateDTO, ReservaUpdateDTO


def _datos_validos():
    return {
        "fecha_inicio": date(2026, 6, 1),
        "fecha_finalizacion": date(2026, 6, 5),
        "numero_personas": 2,
        "numero_vuelo": "AA123",
        "nombre_hotel": "Hotel Central",
    }


def test_reserva_create_dto_acepta_datos_validos():
    dto = ReservaCreateDTO(**_datos_validos())
    assert dto.numero_personas == 2


def test_reserva_create_dto_rechaza_fecha_fin_antes_de_inicio():
    datos = _datos_validos()
    datos["fecha_finalizacion"] = date(2026, 5, 30)

    with pytest.raises(ValidationError):
        ReservaCreateDTO(**datos)


def test_reserva_create_dto_rechaza_numero_personas_cero():
    datos = _datos_validos()
    datos["numero_personas"] = 0

    with pytest.raises(ValidationError):
        ReservaCreateDTO(**datos)


def test_reserva_create_dto_rechaza_campos_obligatorios_faltantes():
    with pytest.raises(ValidationError):
        ReservaCreateDTO(numero_personas=2)


def test_reserva_update_dto_acepta_estado_valido():
    dto = ReservaUpdateDTO(estado="confirmada")
    assert dto.estado == "confirmada"


def test_reserva_update_dto_rechaza_estado_invalido():
    with pytest.raises(ValidationError):
        ReservaUpdateDTO(estado="en_proceso")
