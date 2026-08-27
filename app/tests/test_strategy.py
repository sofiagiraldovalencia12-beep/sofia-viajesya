from datetime import date
from unittest.mock import Mock

from app.patterns.availability_strategy import DisponibilidadVueloStrategy, DisponibilidadHotelStrategy


def test_vuelo_disponible_cuando_activo_y_con_cupo():
    vuelo_mock = Mock(estado="activo", capacidad=50)
    repo_mock = Mock()
    repo_mock.obtener_por_numero.return_value = vuelo_mock

    strategy = DisponibilidadVueloStrategy(repo_mock)
    resultado = strategy.esta_disponible("AA123", date(2026, 1, 1), date(2026, 1, 5), 4)

    assert resultado is True


def test_vuelo_no_disponible_si_no_esta_activo():
    vuelo_mock = Mock(estado="cancelado", capacidad=50)
    repo_mock = Mock()
    repo_mock.obtener_por_numero.return_value = vuelo_mock

    strategy = DisponibilidadVueloStrategy(repo_mock)
    resultado = strategy.esta_disponible("AA123", date(2026, 1, 1), date(2026, 1, 5), 4)

    assert resultado is False


def test_vuelo_no_disponible_si_supera_capacidad():
    vuelo_mock = Mock(estado="activo", capacidad=2)
    repo_mock = Mock()
    repo_mock.obtener_por_numero.return_value = vuelo_mock

    strategy = DisponibilidadVueloStrategy(repo_mock)
    resultado = strategy.esta_disponible("AA123", date(2026, 1, 1), date(2026, 1, 5), 4)

    assert resultado is False


def test_hotel_disponible_si_no_hay_reservas_cruzadas():
    repo_mock = Mock()
    repo_mock.obtener_por_hotel_en_rango.return_value = []

    strategy = DisponibilidadHotelStrategy(repo_mock)
    resultado = strategy.esta_disponible("Hotel Central", date(2026, 1, 1), date(2026, 1, 5), 2)

    assert resultado is True


def test_hotel_no_disponible_si_hay_reservas_cruzadas():
    repo_mock = Mock()
    repo_mock.obtener_por_hotel_en_rango.return_value = [Mock()]

    strategy = DisponibilidadHotelStrategy(repo_mock)
    resultado = strategy.esta_disponible("Hotel Central", date(2026, 1, 1), date(2026, 1, 5), 2)

    assert resultado is False
