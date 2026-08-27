from abc import ABC, abstractmethod

from sqlalchemy.orm import Session


class ServicioFactory(ABC):
    """
    Patrón Factory Method (creacional).

    Encapsula la construcción de cada Servicio junto con sus dependencias
    (repositorio y, cuando aplica, las estrategias de disponibilidad),
    para que los controladores no repitan esa lógica de "cableado" y para
    poder cambiarla en un solo lugar si el servicio necesita una
    dependencia nueva en el futuro.
    """

    @abstractmethod
    def crear_servicio(self, db: Session):
        pass


class VueloServiceFactory(ServicioFactory):
    def crear_servicio(self, db: Session):
        # Import diferido: evita un import circular entre app.patterns y
        # app.services (services importa patterns para Strategy/Adapter,
        # y este factory necesita a services). Al importar dentro del
        # método, ambos paquetes ya están completamente cargados cuando
        # esto se ejecuta.
        from app.repositories.vuelo_repository import VueloRepository
        from app.services.vuelo_service import VueloService

        return VueloService(VueloRepository(db))


class HotelServiceFactory(ServicioFactory):
    def crear_servicio(self, db: Session):
        from app.repositories.hotel_repository import HotelRepository
        from app.services.hotel_service import HotelService

        return HotelService(HotelRepository(db))


class ReservaServiceFactory(ServicioFactory):
    def crear_servicio(self, db: Session):
        from app.repositories.vuelo_repository import VueloRepository
        from app.repositories.hotel_repository import HotelRepository
        from app.repositories.reserva_repository import ReservaRepository
        from app.services.reserva_service import ReservaService
        from app.patterns.availability_strategy import (
            DisponibilidadVueloStrategy,
            DisponibilidadHotelStrategy,
        )

        vuelo_repo = VueloRepository(db)
        hotel_repo = HotelRepository(db)
        reserva_repo = ReservaRepository(db)

        vuelo_strategy = DisponibilidadVueloStrategy(vuelo_repo)
        hotel_strategy = DisponibilidadHotelStrategy(reserva_repo)

        return ReservaService(vuelo_repo, hotel_repo, reserva_repo, vuelo_strategy, hotel_strategy)
