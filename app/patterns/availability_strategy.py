from abc import ABC, abstractmethod
from datetime import date


class DisponibilidadStrategy(ABC):
    """
    Patrón Strategy (comportamiento).

    Encapsula el algoritmo de validación de disponibilidad. Cada entidad
    (Vuelo, Hotel) tiene reglas distintas, pero ReservaService las usa
    de forma uniforme a través de este contrato.
    """

    @abstractmethod
    def esta_disponible(self, identificador: str, fecha_inicio: date, fecha_fin: date, num_personas: int) -> bool:
        pass


class DisponibilidadVueloStrategy(DisponibilidadStrategy):
    """Valida disponibilidad según el estado y la capacidad del vuelo."""

    def __init__(self, vuelo_repository):
        self.vuelo_repository = vuelo_repository

    def esta_disponible(self, numero_vuelo: str, fecha_inicio: date, fecha_fin: date, num_personas: int) -> bool:
        vuelo = self.vuelo_repository.obtener_por_numero(numero_vuelo)
        if vuelo is None or vuelo.estado != "activo":
            return False
        return vuelo.capacidad >= num_personas


class DisponibilidadHotelStrategy(DisponibilidadStrategy):
    """Valida disponibilidad revisando cruces de fechas con otras reservas del hotel."""

    def __init__(self, reserva_repository):
        self.reserva_repository = reserva_repository

    def esta_disponible(self, nombre_hotel: str, fecha_inicio: date, fecha_fin: date, num_personas: int) -> bool:
        reservas_cruzadas = self.reserva_repository.obtener_por_hotel_en_rango(
            nombre_hotel, fecha_inicio, fecha_fin
        )
        return len(reservas_cruzadas) == 0
