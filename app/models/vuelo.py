from datetime import datetime
from typing import List

from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.database import Base


class Vuelo(Base):
    __tablename__ = "vuelos"

    numero_vuelo: Mapped[str] = mapped_column(String(20), primary_key=True)
    origen: Mapped[str] = mapped_column(String(100), nullable=False)
    destino: Mapped[str] = mapped_column(String(100), nullable=False)
    fecha_hora_salida: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    fecha_hora_llegada: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    capacidad: Mapped[int] = mapped_column(Integer, nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="activo")

    reservas: Mapped[List["Reserva"]] = relationship(
        back_populates="vuelo",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Vuelo {self.numero_vuelo}: {self.origen} -> {self.destino}>"
