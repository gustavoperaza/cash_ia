"""
Schemas de Categoría
"""
from typing import Optional
from pydantic import Field, field_validator
from app.schemas.base import BaseSchema, ResponseSchema


# ========== Request Schemas ==========

class CategoriaBase(BaseSchema):
    """Schema base de Categoría"""
    nombre: str = Field(..., min_length=1, max_length=100, description="Nombre de la categoría")
    tipo: str = Field(..., description="Tipo: ingreso o gasto")
    icono: Optional[str] = Field(None, max_length=50, description="Nombre del icono (lucide-react)")
    color: Optional[str] = Field(None, max_length=20, description="Color en hexadecimal")
    descripcion: Optional[str] = Field(None, description="Descripción de la categoría")
    
    @field_validator('tipo')
    @classmethod
    def validate_tipo(cls, v: str) -> str:
        if v not in ['ingreso', 'gasto']:
            raise ValueError('tipo debe ser "ingreso" o "gasto"')
        return v
    
    @field_validator('color')
    @classmethod
    def validate_color(cls, v: Optional[str]) -> Optional[str]:
        if v and not v.startswith('#'):
            raise ValueError('color debe empezar con #')
        return v


class CategoriaCreate(CategoriaBase):
    """Schema para crear categoría"""
    pass


class CategoriaUpdate(BaseSchema):
    """Schema para actualizar categoría"""
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    icono: Optional[str] = Field(None, max_length=50)
    color: Optional[str] = Field(None, max_length=20)
    descripcion: Optional[str] = None
    activa: Optional[bool] = None


# ========== Response Schemas ==========

class CategoriaResponse(ResponseSchema):
    """Schema de respuesta de Categoría"""
    usuario_id: Optional[int]
    nombre: str
    tipo: str
    icono: Optional[str]
    color: Optional[str]
    descripcion: Optional[str]
    es_predeterminada: bool
    activa: bool


class CategoriaSimple(BaseSchema):
    """Schema simplificado de Categoría"""
    id: int
    nombre: str
    tipo: str
    icono: Optional[str]
    color: Optional[str]


class CategoriaWithStats(CategoriaResponse):
    """Categoría con estadísticas"""
    total_transacciones: int
    monto_total: float