from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.dtos.vuelo_dto import VueloResponseDTO
from app.dtos.hotel_dto import HotelResponseDTO

ESTADOS_VALIDOS = {"pendiente", "confirmada", "cancelada"}


class ReservaBaseDTO(BaseModel):
    fecha_inicio: date
    fecha_finalizacion: date
    numero_personas: int = Field(..., gt=0)

    @model_validator(mode="after")
    def validar_fechas(self):
        if self.fecha_finalizacion <= self.fecha_inicio:
            raise ValueError("La fecha de finalización debe ser posterior a la fecha de inicio")
        return self


class ReservaCreateDTO(ReservaBaseDTO):
    numero_vuelo: str = Field(..., min_length=3, max_length=20)
    nombre_hotel: str = Field(..., min_length=2, max_length=100)


class ReservaUpdateDTO(BaseModel):
    fecha_inicio: Optional[date] = None
    fecha_finalizacion: Optional[date] = None
    numero_personas: Optional[int] = Field(None, gt=0)
    estado: Optional[str] = None

    @model_validator(mode="after")
    def validar_estado(self):
        if self.estado is not None and self.estado.strip().lower() not in ESTADOS_VALIDOS:
            raise ValueError(f"Estado inválido. Use uno de: {', '.join(sorted(ESTADOS_VALIDOS))}")
        return self


class ReservaResponseDTO(ReservaBaseDTO):
    model_config = ConfigDict(from_attributes=True)

    codigo: str
    fecha_reserva: datetime
    estado: str
    vuelo: VueloResponseDTO
    hotel: HotelResponseDTO
