from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class VueloBaseDTO(BaseModel):
    origen: str = Field(..., min_length=2, max_length=100)
    destino: str = Field(..., min_length=2, max_length=100)
    fecha_hora_salida: datetime
    fecha_hora_llegada: datetime
    capacidad: int = Field(..., gt=0)
    estado: str = Field(default="activo", max_length=20)

    @model_validator(mode="after")
    def validar_fechas(self):
        if self.fecha_hora_llegada <= self.fecha_hora_salida:
            raise ValueError("La fecha de llegada debe ser posterior a la de salida")
        return self

    @field_validator("destino")
    @classmethod
    def destino_diferente_origen(cls, v, info):
        origen = info.data.get("origen")
        if origen and v.strip().lower() == origen.strip().lower():
            raise ValueError("El destino no puede ser igual al origen")
        return v


class VueloCreateDTO(VueloBaseDTO):
    numero_vuelo: str = Field(..., min_length=3, max_length=20)


class VueloUpdateDTO(BaseModel):
    origen: Optional[str] = Field(None, min_length=2, max_length=100)
    destino: Optional[str] = Field(None, min_length=2, max_length=100)
    fecha_hora_salida: Optional[datetime] = None
    fecha_hora_llegada: Optional[datetime] = None
    capacidad: Optional[int] = Field(None, gt=0)
    estado: Optional[str] = Field(None, max_length=20)


class VueloResponseDTO(VueloBaseDTO):
    model_config = ConfigDict(from_attributes=True)

    numero_vuelo: str
