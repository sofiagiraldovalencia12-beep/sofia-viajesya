from typing import Optional

from fastapi import HTTPException, status

from app.repositories.vuelo_repository import VueloRepository
from app.repositories.hotel_repository import HotelRepository
from app.repositories.reserva_repository import ReservaRepository
from app.dtos.reserva_dto import ReservaCreateDTO, ReservaUpdateDTO
from app.patterns.availability_strategy import DisponibilidadStrategy
from app.patterns.notificacion_adapter import NotificacionService, EmailNotificacionAdapter


class ReservaService:
    """
    Orquesta la creación de reservas.

    Usa el patrón Strategy (self.vuelo_strategy / self.hotel_strategy) para
    validar disponibilidad, y el patrón Adapter (self.notificador) para
    notificar la confirmación sin acoplarse a un proveedor concreto.
    """

    def __init__(
        self,
        vuelo_repository: VueloRepository,
        hotel_repository: HotelRepository,
        reserva_repository: ReservaRepository,
        vuelo_strategy: DisponibilidadStrategy,
        hotel_strategy: DisponibilidadStrategy,
        notificador: Optional[NotificacionService] = None,
    ):
        self.vuelo_repository = vuelo_repository
        self.hotel_repository = hotel_repository
        self.reserva_repository = reserva_repository
        self.vuelo_strategy = vuelo_strategy
        self.hotel_strategy = hotel_strategy
        self.notificador = notificador or EmailNotificacionAdapter()

    def obtener_todas(self):
        return self.reserva_repository.obtener_todas()

    def obtener_por_codigo(self, codigo: str):
        reserva = self.reserva_repository.obtener_por_codigo(codigo)
        if reserva is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reserva no encontrada")
        return reserva

    def crear(self, dto: ReservaCreateDTO):
        vuelo = self.vuelo_repository.obtener_por_numero(dto.numero_vuelo)
        if vuelo is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vuelo no encontrado")

        hotel = self.hotel_repository.obtener_por_nombre(dto.nombre_hotel)
        if hotel is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hotel no encontrado")

        if not self.vuelo_strategy.esta_disponible(
            dto.numero_vuelo, dto.fecha_inicio, dto.fecha_finalizacion, dto.numero_personas
        ):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="El vuelo no tiene disponibilidad")

        if not self.hotel_strategy.esta_disponible(
            dto.nombre_hotel, dto.fecha_inicio, dto.fecha_finalizacion, dto.numero_personas
        ):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="El hotel no tiene disponibilidad en esas fechas"
            )

        reserva = self.reserva_repository.crear(dto)

        self.notificador.enviar(
            destinatario=hotel.correo,
            asunto="Reserva confirmada - VIAJAYA",
            mensaje=f"Tu reserva {reserva.codigo} ha sido creada exitosamente.",
        )

        return reserva

    def actualizar(self, codigo: str, dto: ReservaUpdateDTO):
        reserva = self.reserva_repository.actualizar(codigo, dto)
        if reserva is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reserva no encontrada")
        return reserva
