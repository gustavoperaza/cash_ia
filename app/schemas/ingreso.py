"""
Schemas de Ingreso
"""
from datetime import date
from decimal import Decimal
from typing import Optional
from uuid import UUID
from pydantic import Field, field_validator
from app.schemas.base import BaseSchema, ResponseSchema
from app.schemas.categoria import CategoriaSimple


# ========== Request Schemas ==========

class IngresoBase(BaseSchema):
    """Schema base de Ingreso"""
    categoria_id: int = Field(..., gt=0, description="ID de la categoría")
    titulo: str = Field(..., min_length=1, max_length=255, description="Título del ingreso")
    descripcion: Optional[str] = Field(None, description="Descripción detallada")
    importe: Decimal = Field(..., gt=0, description="Monto del ingreso")
    fecha: date = Field(..., description="Fecha del ingreso")
    metodo_pago: str = Field(..., description="Método de pago")
    tipo_ingreso: str = Field(..., description="Tipo: nomina u otro")
    subcategoria: Optional[str] = Field(None, max_length=100, description="Subcategoría si es 'otro'")
    
    @field_validator('metodo_pago')
    @classmethod
    def validate_metodo_pago(cls, v: str) -> str:
        allowed = ['efectivo', 'transferencia', 'tc', 'td']
        if v not in allowed:
            raise ValueError(f'metodo_pago debe ser uno de: {", ".join(allowed)}')
        return v
    
    @field_validator('tipo_ingreso')
    @classmethod
    def validate_tipo_ingreso(cls, v: str) -> str:
        if v not in ['nomina', 'otro']:
            raise ValueError('tipo_ingreso debe ser "nomina" u "otro"')
        return v
    
    @field_validator('importe')
    @classmethod
    def validate_importe(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError('El importe debe ser mayor a 0')
        # Redondear a 2 decimales
        return round(v, 2)


class IngresoCreate(IngresoBase):
    """Schema para crear ingreso"""
    pass


class IngresoUpdate(BaseSchema):
    """Schema para actualizar ingreso"""
    categoria_id: Optional[int] = Field(None, gt=0)
    titulo: Optional[str] = Field(None, min_length=1, max_length=255)
    descripcion: Optional[str] = None
    importe: Optional[Decimal] = Field(None, gt=0)
    fecha: Optional[date] = None
    metodo_pago: Optional[str] = None
    subcategoria: Optional[str] = Field(None, max_length=100)


# ========== Response Schemas ==========

class IngresoResponse(ResponseSchema):
    """Schema de respuesta de Ingreso"""
    uuid: UUID
    usuario_id: int
    categoria_id: int
    titulo: str
    descripcion: Optional[str]
    importe: Decimal
    fecha: date
    metodo_pago: str
    tipo_ingreso: str
    subcategoria: Optional[str]


class IngresoWithCategoria(IngresoResponse):
    """Ingreso con información de categoría"""
    categoria: CategoriaSimple


class IngresoSimple(BaseSchema):
    """Schema simplificado de Ingreso"""
    id: int
    uuid: UUID
    titulo: str
    importe: Decimal
    fecha: date
    categoria_id: int


# ========== Filter Schemas ==========

class IngresoFilter(BaseSchema):
    """Filtros para listar ingresos"""
    categoria_id: Optional[int] = None
    tipo_ingreso: Optional[str] = None
    metodo_pago: Optional[str] = None
    fecha_desde: Optional[date] = None
    fecha_hasta: Optional[date] = None
    importe_min: Optional[Decimal] = None
    importe_max: Optional[Decimal] = None
    search: Optional[str] = Field(None, description="Buscar en título o descripción")


# ========== Stats Schemas ==========

class IngresoStats(BaseSchema):
    """Estadísticas de ingresos"""
    total_ingresos: int
    monto_total: Decimal
    promedio: Decimal
    ingreso_mayor: Decimal
    ingreso_menor: Decimal