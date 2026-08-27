from datetime import date
from unittest.mock import Mock

import pytest
from fastapi import HTTPException

from app.services.reserva_service import ReservaService
from app.dtos.reserva_dto import ReservaCreateDTO


def _crear_service(vuelo_disponible=True, hotel_disponible=True):
    vuelo_repo = Mock()
    vuelo_repo.obtener_por_numero.return_value = Mock()

    hotel_repo = Mock()
    hotel_repo.obtener_por_nombre.return_value = Mock(correo="hotel@test.com")

    reserva_repo = Mock()
    reserva_repo.crear.return_value = Mock(codigo="RES-TEST01")

    vuelo_strategy = Mock()
    vuelo_strategy.esta_disponible.return_value = vuelo_disponible

    hotel_strategy = Mock()
    hotel_strategy.esta_disponible.return_value = hotel_disponible

    notificador = Mock()
    notificador.enviar.return_value = True

    service = ReservaService(
        vuelo_repository=vuelo_repo,
        hotel_repository=hotel_repo,
        reserva_repository=reserva_repo,
        vuelo_strategy=vuelo_strategy,
        hotel_strategy=hotel_strategy,
        notificador=notificador,
    )
    return service, notificador, vuelo_repo, hotel_repo, reserva_repo


def _dto():
    return ReservaCreateDTO(
        fecha_inicio=date(2026, 6, 1),
        fecha_finalizacion=date(2026, 6, 5),
        numero_personas=2,
        numero_vuelo="AA123",
        nombre_hotel="Hotel Central",
    )


# ---- Creación (registro) ----

def test_crear_reserva_exitosa_envia_notificacion():
    service, notificador, *_ = _crear_service()

    reserva = service.crear(_dto())

    assert reserva.codigo == "RES-TEST01"
    notificador.enviar.assert_called_once()


def test_crear_reserva_falla_si_vuelo_no_existe():
    service, notificador, vuelo_repo, *_ = _crear_service()
    vuelo_repo.obtener_por_numero.return_value = None

    with pytest.raises(HTTPException) as exc:
        service.crear(_dto())

    assert exc.value.status_code == 404
    notificador.enviar.assert_not_called()


def test_crear_reserva_falla_si_hotel_no_existe():
    service, notificador, _, hotel_repo, _ = _crear_service()
    hotel_repo.obtener_por_nombre.return_value = None

    with pytest.raises(HTTPException) as exc:
        service.crear(_dto())

    assert exc.value.status_code == 404
    notificador.enviar.assert_not_called()


def test_crear_reserva_falla_si_vuelo_no_disponible():
    service, notificador, *_ = _crear_service(vuelo_disponible=False)

    with pytest.raises(HTTPException) as exc:
        service.crear(_dto())

    assert exc.value.status_code == 409
    notificador.enviar.assert_not_called()


def test_crear_reserva_falla_si_hotel_no_disponible():
    service, notificador, *_ = _crear_service(hotel_disponible=False)

    with pytest.raises(HTTPException) as exc:
        service.crear(_dto())

    assert exc.value.status_code == 409
    notificador.enviar.assert_not_called()


# ---- Consulta ----

def test_obtener_todas_retorna_lista_del_repositorio():
    service, _, _, _, reserva_repo = _crear_service()
    reserva_repo.obtener_todas.return_value = [Mock(), Mock()]

    resultado = service.obtener_todas()

    assert len(resultado) == 2


def test_obtener_por_codigo_retorna_reserva_si_existe():
    service, _, _, _, reserva_repo = _crear_service()
    reserva_mock = Mock()
    reserva_repo.obtener_por_codigo.return_value = reserva_mock

    resultado = service.obtener_por_codigo("RES-TEST01")

    assert resultado is reserva_mock


def test_obtener_por_codigo_lanza_404_si_no_existe():
    service, _, _, _, reserva_repo = _crear_service()
    reserva_repo.obtener_por_codigo.return_value = None

    with pytest.raises(HTTPException) as exc:
        service.obtener_por_codigo("RES-INEXISTENTE")

    assert exc.value.status_code == 404


# ---- Actualización ----

def test_actualizar_reserva_exitosa():
    service, _, _, _, reserva_repo = _crear_service()
    reserva_repo.actualizar.return_value = Mock()

    resultado = service.actualizar("RES-TEST01", Mock())

    assert resultado is reserva_repo.actualizar.return_value


def test_actualizar_reserva_inexistente_lanza_404():
    service, _, _, _, reserva_repo = _crear_service()
    reserva_repo.actualizar.return_value = None

    with pytest.raises(HTTPException) as exc:
        service.actualizar("RES-INEXISTENTE", Mock())

    assert exc.value.status_code == 404
