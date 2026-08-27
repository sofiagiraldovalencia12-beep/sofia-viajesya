from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.hotel_service import HotelService
from app.patterns.servicio_factory import HotelServiceFactory
from app.dtos.hotel_dto import HotelCreateDTO, HotelUpdateDTO, HotelResponseDTO

router = APIRouter(prefix="/hoteles", tags=["Hoteles"])


def get_hotel_service(db: Session = Depends(get_db)) -> HotelService:
    # Patrón Factory Method
    return HotelServiceFactory().crear_servicio(db)


@router.get("/", response_model=List[HotelResponseDTO])
def obtener_todos(service: HotelService = Depends(get_hotel_service)):
    return service.obtener_todos()


@router.get("/{nombre}", response_model=HotelResponseDTO)
def obtener_por_nombre(nombre: str, service: HotelService = Depends(get_hotel_service)):
    return service.obtener_por_nombre(nombre)


@router.post("/", response_model=HotelResponseDTO, status_code=status.HTTP_201_CREATED)
def crear(dto: HotelCreateDTO, service: HotelService = Depends(get_hotel_service)):
    return service.crear(dto)


@router.put("/{nombre}", response_model=HotelResponseDTO)
def actualizar(nombre: str, dto: HotelUpdateDTO, service: HotelService = Depends(get_hotel_service)):
    return service.actualizar(nombre, dto)
