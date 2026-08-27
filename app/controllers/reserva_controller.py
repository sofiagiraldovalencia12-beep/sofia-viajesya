from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.reserva_service import ReservaService
from app.patterns.servicio_factory import ReservaServiceFactory
from app.dtos.reserva_dto import ReservaCreateDTO, ReservaUpdateDTO, ReservaResponseDTO

router = APIRouter(prefix="/reservas", tags=["Reservas"])


def get_reserva_service(db: Session = Depends(get_db)) -> ReservaService:
    # Patrón Factory Method: ReservaServiceFactory arma el servicio junto
    # con sus 2 repositorios extra y las 2 estrategias de disponibilidad
    # (patrón Strategy), sin que el controlador conozca ese detalle.
    return ReservaServiceFactory().crear_servicio(db)


@router.get("/", response_model=List[ReservaResponseDTO])
def obtener_todas(service: ReservaService = Depends(get_reserva_service)):
    return service.obtener_todas()


@router.get("/{codigo}", response_model=ReservaResponseDTO)
def obtener_por_codigo(codigo: str, service: ReservaService = Depends(get_reserva_service)):
    return service.obtener_por_codigo(codigo)


@router.post("/", response_model=ReservaResponseDTO, status_code=status.HTTP_201_CREATED)
def crear(dto: ReservaCreateDTO, service: ReservaService = Depends(get_reserva_service)):
    return service.crear(dto)


@router.put("/{codigo}", response_model=ReservaResponseDTO)
def actualizar(codigo: str, dto: ReservaUpdateDTO, service: ReservaService = Depends(get_reserva_service)):
    return service.actualizar(codigo, dto)
