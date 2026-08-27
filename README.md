# VIAJAYA

API REST para la gestión de vuelos, hoteles y reservas, desarrollada con **FastAPI** y **PostgreSQL**, como parte del taller de Diseño de Sistemas de Información.

## 📋 Descripción

VIAJAYA administra vuelos y hoteles, y gestiona reservas que combinan ambos servicios, validando disponibilidad antes de confirmar cada reserva y notificando al cliente una vez creada.

Arquitectura por capas: **DTOs → Controladores → Servicios → Repositorios**, aplicando principios **SOLID** y 3 patrones de diseño.

## 🧱 Entidades

- **Vuelo:** numero_vuelo, origen, destino, fecha_hora_salida, fecha_hora_llegada, capacidad, estado.
- **Hotel:** nombre, direccion, ciudad, telefono, correo, categoria.
- **Reserva:** codigo, fecha_reserva, fecha_inicio, fecha_finalizacion, numero_personas, vuelo, hotel, estado.

## 🎨 Patrones de diseño implementados

| Categoría | Patrón | Ubicación | Rol |
|---|---|---|---|
| Creacional | **Singleton** | `app/config/database.py` | Una única instancia del engine de PostgreSQL |
| Creacional | **Factory Method** | `app/patterns/servicio_factory.py` | Encapsula la construcción de cada `Service` (con su repositorio y, en el caso de Reserva, sus estrategias) según el tipo de entidad |
| Estructural | **Adapter** | `app/patterns/notificacion_adapter.py` | Traduce SDKs externos (email/SMS) hacia `NotificacionService` |
| Comportamiento | **Strategy** | `app/patterns/availability_strategy.py` | Encapsula la validación de disponibilidad de Vuelo y Hotel |

Los controladores (`app/controllers/*.py`) usan las fábricas (`VueloServiceFactory`, `HotelServiceFactory`, `ReservaServiceFactory`) en vez de construir cada servicio a mano. `ReservaServiceFactory` es la que más trabajo encapsula: arma 3 repositorios y 2 estrategias (Strategy) para entregar un `ReservaService` completamente listo, que además usa el Adapter de notificaciones.

## 📂 Estructura del proyecto

```text
app/
├── main.py
├── config/
│   ├── database.py       # Singleton + conexión a PostgreSQL
│   └── settings.py
├── models/                # Entidades SQLAlchemy
├── dtos/                  # Esquemas Pydantic (create/update/response)
├── repositories/          # Acceso a datos
├── services/              # Reglas de negocio (usa Strategy + Adapter)
├── controllers/           # Rutas de FastAPI
├── patterns/               # Strategy y Adapter
└── tests/                  # Pruebas unitarias
alembic/                    # Migraciones de base de datos
```

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/[tu-usuario]/[nombre]-viajesya.git
cd [nombre]-viajesya
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv venv
```

**Windows (PowerShell):** `venv\Scripts\Activate.ps1`
**Windows (CMD):** `venv\Scripts\activate`
**Linux / Mac:** `source venv/bin/activate`

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar la base de datos

Crea una base de datos local en PostgreSQL (ej. `viajesya_db`).

### 5. Configurar las variables de entorno

Copia `.env.example` a `.env` y ajusta los valores:

```bash
cp .env.example .env
```

```
DATABASE_URL=postgresql+psycopg://usuario:password@localhost:5432/viajesya_db
```

### 6. Ejecutar las migraciones

```bash
alembic revision --autogenerate -m "Crear tablas iniciales"
alembic upgrade head
```

## ▶️ Ejecución

```bash
uvicorn app.main:app --reload
```

- **Base:** http://127.0.0.1:8000
- **Swagger:** http://127.0.0.1:8000/docs
- **Salud:** http://127.0.0.1:8000/health

## 🧪 Pruebas

```bash
pytest
```

**55 pruebas** organizadas así:

| Archivo | Qué cubre |
|---|---|
| `test_vuelo_dto.py`, `test_hotel_dto.py`, `test_reserva_dto.py` | Validación de los DTOs con datos válidos e inválidos (fechas, correos, categorías, positivos, campos obligatorios) |
| `test_vuelo_service.py`, `test_hotel_service.py` | Registro, consulta, actualización, duplicados (409) y elementos inexistentes (404) |
| `test_reserva_service.py` | Igual que arriba + conflictos de negocio (vuelo/hotel sin disponibilidad) simulando repositorios y estrategias con `Mock` |
| `test_strategy.py` | Patrón **Strategy** (disponibilidad de vuelo y hotel) |
| `test_notificacion_adapter.py` | Patrón **Adapter** (traducción hacia proveedores de notificación) |
| `test_singleton_database.py` | Patrón **Singleton** (misma instancia de conexión) |
| `test_factory_method.py` | Patrón **Factory Method** (cada fábrica arma el servicio correcto con sus dependencias) |

## ✅ Principios SOLID — evidencia en el código

| Principio | Dónde se evidencia |
|---|---|
| **S — Responsabilidad única** | `app/controllers/*.py` solo enrutan y delegan; `app/services/*.py` solo valida reglas de negocio; `app/repositories/*.py` solo ejecuta consultas SQL. Ninguna clase mezcla estas responsabilidades. |
| **O — Abierto/cerrado** | `DisponibilidadStrategy` (`app/patterns/availability_strategy.py`) permite agregar una nueva regla de disponibilidad (ej. para un futuro "Transporte") creando una clase nueva, sin modificar `ReservaService`. Lo mismo aplica a `NotificacionService`: agregar un `WhatsAppNotificacionAdapter` no requiere tocar el servicio. |
| **L — Sustitución de Liskov** | Cualquier implementación de `DisponibilidadStrategy` (`DisponibilidadVueloStrategy`, `DisponibilidadHotelStrategy`) o de `NotificacionService` (`EmailNotificacionAdapter`, `SMSNotificacionAdapter`) puede sustituirse sin romper `ReservaService`, ya que todas cumplen el mismo contrato. |
| **I — Segregación de interfaces** | `DisponibilidadStrategy` y `NotificacionService` (`app/patterns/`) son interfaces pequeñas con un único método cada una — ningún cliente se ve forzado a implementar métodos que no usa. |
| **D — Inversión de dependencias** | `ReservaService` (`app/services/reserva_service.py`) depende de las abstracciones `DisponibilidadStrategy` y `NotificacionService`, no de sus implementaciones concretas. Esas dependencias se inyectan desde `ReservaServiceFactory` (`app/patterns/servicio_factory.py`), no las construye el propio servicio. |

## 🌐 Despliegue

Pensado para desplegarse en [Railway](https://railway.app/) junto con su base de datos PostgreSQL.

- **Variables de entorno requeridas:** `DATABASE_URL`

## 👤 Autor

_Jacobo_ — Taller de Diseño de Sistemas de Información
