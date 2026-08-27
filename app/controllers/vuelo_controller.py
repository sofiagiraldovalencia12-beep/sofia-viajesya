from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.vuelo_service import VueloService
from app.patterns.servicio_factory import VueloServiceFactory
from app.dtos.vuelo_dto import VueloCreateDTO, VueloUpdateDTO, VueloResponseDTO

router = APIRouter(prefix="/vuelos", tags=["Vuelos"])


def get_vuelo_service(db: Session = Depends(get_db)) -> VueloService:
    # Patrón Factory Method: la construcción del servicio (con su repositorio)
    # queda encapsulada en VueloServiceFactory.
    return VueloServiceFactory().crear_servicio(db)


@router.get("/", response_model=List[VueloResponseDTO])
def obtener_todos(service: VueloService = Depends(get_vuelo_service)):
    return service.obtener_todos()


@router.get("/{numero_vuelo}", response_model=VueloResponseDTO)
def obtener_por_numero(numero_vuelo: str, service: VueloService = Depends(get_vuelo_service)):
    return service.obtener_por_numero(numero_vuelo)


@router.post("/", response_model=VueloResponseDTO, status_code=status.HTTP_201_CREATED)
def crear(dto: VueloCreateDTO, service: VueloService = Depends(get_vuelo_service)):
    return service.crear(dto)


@router.put("/{numero_vuelo}", response_model=VueloResponseDTO)
def actualizar(numero_vuelo: str, dto: VueloUpdateDTO, service: VueloService = Depends(get_vuelo_service)):
    return service.actualizar(numero_vuelo, dto)
