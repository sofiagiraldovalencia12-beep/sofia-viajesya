from fastapi import HTTPException, status

from app.repositories.hotel_repository import HotelRepository
from app.dtos.hotel_dto import HotelCreateDTO, HotelUpdateDTO


class HotelService:
    def __init__(self, hotel_repository: HotelRepository):
        self.hotel_repository = hotel_repository

    def obtener_todos(self):
        return self.hotel_repository.obtener_todos()

    def obtener_por_nombre(self, nombre: str):
        hotel = self.hotel_repository.obtener_por_nombre(nombre)
        if hotel is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hotel no encontrado")
        return hotel

    def crear(self, dto: HotelCreateDTO):
        existente = self.hotel_repository.obtener_por_nombre(dto.nombre)
        if existente is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Ya existe un hotel con ese nombre")
        return self.hotel_repository.crear(dto)

    def actualizar(self, nombre: str, dto: HotelUpdateDTO):
        hotel = self.hotel_repository.actualizar(nombre, dto)
        if hotel is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hotel no encontrado")
        return hotel
