from unittest.mock import MagicMock

from app.patterns.servicio_factory import (
    VueloServiceFactory,
    HotelServiceFactory,
    ReservaServiceFactory,
)
from app.services.vuelo_service import VueloService
from app.services.hotel_service import HotelService
from app.services.reserva_service import ReservaService
from app.patterns.availability_strategy import DisponibilidadVueloStrategy, DisponibilidadHotelStrategy


def test_vuelo_service_factory_crea_vuelo_service():
    db_mock = MagicMock()
    factory = VueloServiceFactory()

    servicio = factory.crear_servicio(db_mock)

    assert isinstance(servicio, VueloService)


def test_hotel_service_factory_crea_hotel_service():
    db_mock = MagicMock()
    factory = HotelServiceFactory()

    servicio = factory.crear_servicio(db_mock)

    assert isinstance(servicio, HotelService)


def test_reserva_service_factory_crea_reserva_service_con_estrategias_correctas():
    db_mock = MagicMock()
    factory = ReservaServiceFactory()

    servicio = factory.crear_servicio(db_mock)

    assert isinstance(servicio, ReservaService)
    assert isinstance(servicio.vuelo_strategy, DisponibilidadVueloStrategy)
    assert isinstance(servicio.hotel_strategy, DisponibilidadHotelStrategy)
