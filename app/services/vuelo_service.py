from fastapi import HTTPException, status

from app.repositories.vuelo_repository import VueloRepository
from app.dtos.vuelo_dto import VueloCreateDTO, VueloUpdateDTO


class VueloService:
    def __init__(self, vuelo_repository: VueloRepository):
        self.vuelo_repository = vuelo_repository

    def obtener_todos(self):
        return self.vuelo_repository.obtener_todos()

    def obtener_por_numero(self, numero_vuelo: str):
        vuelo = self.vuelo_repository.obtener_por_numero(numero_vuelo)
        if vuelo is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vuelo no encontrado")
        return vuelo

    def crear(self, dto: VueloCreateDTO):
        existente = self.vuelo_repository.obtener_por_numero(dto.numero_vuelo)
        if existente is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Ya existe un vuelo con ese número")
        return self.vuelo_repository.crear(dto)

    def actualizar(self, numero_vuelo: str, dto: VueloUpdateDTO):
        vuelo = self.vuelo_repository.actualizar(numero_vuelo, dto)
        if vuelo is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vuelo no encontrado")
        return vuelo
