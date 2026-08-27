from datetime import date, datetime

from sqlalchemy import String, Integer, Date, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.database import Base


class Reserva(Base):
    __tablename__ = "reservas"

    codigo: Mapped[str] = mapped_column(String(30), primary_key=True)
    fecha_reserva: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    fecha_inicio: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_finalizacion: Mapped[date] = mapped_column(Date, nullable=False)
    numero_personas: Mapped[int] = mapped_column(Integer, nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="pendiente")

    numero_vuelo: Mapped[str] = mapped_column(String(20), ForeignKey("vuelos.numero_vuelo"), nullable=False)
    nombre_hotel: Mapped[str] = mapped_column(String(100), ForeignKey("hoteles.nombre"), nullable=False)

    vuelo: Mapped["Vuelo"] = relationship(back_populates="reservas")
    hotel: Mapped["Hotel"] = relationship(back_populates="reservas")

    def __repr__(self) -> str:
        return f"<Reserva {self.codigo}: vuelo={self.numero_vuelo}, hotel={self.nombre_hotel}>"
