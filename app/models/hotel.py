from typing import List

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.database import Base


class Hotel(Base):
    __tablename__ = "hoteles"

    nombre: Mapped[str] = mapped_column(String(100), primary_key=True)
    direccion: Mapped[str] = mapped_column(String(200), nullable=False)
    ciudad: Mapped[str] = mapped_column(String(100), nullable=False)
    telefono: Mapped[str] = mapped_column(String(20), nullable=False)
    correo: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    categoria: Mapped[str] = mapped_column(String(20), nullable=False)

    reservas: Mapped[List["Reserva"]] = relationship(
        back_populates="hotel",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Hotel {self.nombre} ({self.ciudad})>"
