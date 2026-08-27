from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

CATEGORIAS_VALIDAS = {"1 estrella", "2 estrellas", "3 estrellas", "4 estrellas", "5 estrellas"}


class HotelBaseDTO(BaseModel):
    direccion: str = Field(..., min_length=5, max_length=200)
    ciudad: str = Field(..., min_length=2, max_length=100)
    telefono: str = Field(..., min_length=7, max_length=20)
    correo: EmailStr
    categoria: str

    @field_validator("categoria")
    @classmethod
    def validar_categoria(cls, v):
        if v.strip().lower() not in CATEGORIAS_VALIDAS:
            raise ValueError(f"Categoría inválida. Use una de: {', '.join(sorted(CATEGORIAS_VALIDAS))}")
        return v

    @field_validator("telefono")
    @classmethod
    def validar_telefono(cls, v):
        if not v.replace("+", "").replace(" ", "").isdigit():
            raise ValueError("El teléfono solo debe contener números, espacios o '+'")
        return v


class HotelCreateDTO(HotelBaseDTO):
    nombre: str = Field(..., min_length=2, max_length=100)


class HotelUpdateDTO(BaseModel):
    direccion: Optional[str] = Field(None, min_length=5, max_length=200)
    ciudad: Optional[str] = Field(None, min_length=2, max_length=100)
    telefono: Optional[str] = Field(None, min_length=7, max_length=20)
    correo: Optional[EmailStr] = None
    categoria: Optional[str] = None


class HotelResponseDTO(HotelBaseDTO):
    model_config = ConfigDict(from_attributes=True)

    nombre: str
