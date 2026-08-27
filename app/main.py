from fastapi import FastAPI

from app.controllers import vuelo_controller, hotel_controller, reserva_controller

app = FastAPI(
    title="VIAJAYA API",
    description="API para gestión de vuelos, hoteles y reservas.",
    version="1.0.0",
)

app.include_router(vuelo_controller.router)
app.include_router(hotel_controller.router)
app.include_router(reserva_controller.router)


@app.get("/health", tags=["Salud"])
def health_check():
    return {"status": "ok"}
