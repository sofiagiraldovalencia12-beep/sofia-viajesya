from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.vuelo import Vuelo
from app.dtos.vuelo_dto import VueloCreateDTO, VueloUpdateDTO


class VueloRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todos(self) -> List[Vuelo]:
        return self.db.query(Vuelo).all()

    def obtener_por_numero(self, numero_vuelo: str) -> Optional[Vuelo]:
        return self.db.query(Vuelo).filter(Vuelo.numero_vuelo == numero_vuelo).first()

    def crear(self, dto: VueloCreateDTO) -> Vuelo:
        vuelo = Vuelo(**dto.model_dump())
        self.db.add(vuelo)
        self.db.commit()
        self.db.refresh(vuelo)
        return vuelo

    def actualizar(self, numero_vuelo: str, dto: VueloUpdateDTO) -> Optional[Vuelo]:
        vuelo = self.obtener_por_numero(numero_vuelo)
        if vuelo is None:
            return None
        for campo, valor in dto.model_dump(exclude_unset=True).items():
            setattr(vuelo, campo, valor)
        self.db.commit()
        self.db.refresh(vuelo)
        return vuelo
