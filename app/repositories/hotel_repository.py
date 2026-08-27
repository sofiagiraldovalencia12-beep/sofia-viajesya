from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.hotel import Hotel
from app.dtos.hotel_dto import HotelCreateDTO, HotelUpdateDTO


class HotelRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todos(self) -> List[Hotel]:
        return self.db.query(Hotel).all()

    def obtener_por_nombre(self, nombre: str) -> Optional[Hotel]:
        return self.db.query(Hotel).filter(Hotel.nombre == nombre).first()

    def crear(self, dto: HotelCreateDTO) -> Hotel:
        hotel = Hotel(**dto.model_dump())
        self.db.add(hotel)
        self.db.commit()
        self.db.refresh(hotel)
        return hotel

    def actualizar(self, nombre: str, dto: HotelUpdateDTO) -> Optional[Hotel]:
        hotel = self.obtener_por_nombre(nombre)
        if hotel is None:
            return None
        for campo, valor in dto.model_dump(exclude_unset=True).items():
            setattr(hotel, campo, valor)
        self.db.commit()
        self.db.refresh(hotel)
        return hotel
