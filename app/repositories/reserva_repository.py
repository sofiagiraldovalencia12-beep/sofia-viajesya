import uuid
from datetime import date
from typing import List, Optional

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.models.reserva import Reserva
from app.dtos.reserva_dto import ReservaCreateDTO, ReservaUpdateDTO


class ReservaRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todas(self) -> List[Reserva]:
        return self.db.query(Reserva).all()

    def obtener_por_codigo(self, codigo: str) -> Optional[Reserva]:
        return self.db.query(Reserva).filter(Reserva.codigo == codigo).first()

    def obtener_por_hotel_en_rango(self, nombre_hotel: str, fecha_inicio: date, fecha_fin: date) -> List[Reserva]:
        """Usado por DisponibilidadHotelStrategy para detectar cruces de fechas."""
        return (
            self.db.query(Reserva)
            .filter(
                Reserva.nombre_hotel == nombre_hotel,
                Reserva.estado != "cancelada",
                or_(
                    and_(Reserva.fecha_inicio <= fecha_inicio, Reserva.fecha_finalizacion > fecha_inicio),
                    and_(Reserva.fecha_inicio < fecha_fin, Reserva.fecha_finalizacion >= fecha_fin),
                    and_(Reserva.fecha_inicio >= fecha_inicio, Reserva.fecha_finalizacion <= fecha_fin),
                ),
            )
            .all()
        )

    def crear(self, dto: ReservaCreateDTO) -> Reserva:
        reserva = Reserva(
            codigo=f"RES-{uuid.uuid4().hex[:8].upper()}",
            fecha_inicio=dto.fecha_inicio,
            fecha_finalizacion=dto.fecha_finalizacion,
            numero_personas=dto.numero_personas,
            numero_vuelo=dto.numero_vuelo,
            nombre_hotel=dto.nombre_hotel,
            estado="pendiente",
        )
        self.db.add(reserva)
        self.db.commit()
        self.db.refresh(reserva)
        return reserva

    def actualizar(self, codigo: str, dto: ReservaUpdateDTO) -> Optional[Reserva]:
        reserva = self.obtener_por_codigo(codigo)
        if reserva is None:
            return None
        for campo, valor in dto.model_dump(exclude_unset=True).items():
            setattr(reserva, campo, valor)
        self.db.commit()
        self.db.refresh(reserva)
        return reserva
