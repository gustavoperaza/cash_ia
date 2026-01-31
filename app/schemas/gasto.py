"""
Schemas de Gasto
"""
from datetime import date
from decimal import Decimal
from typing import Optional
from uuid import UUID
from pydantic import Field, field_validator
from app.schemas.base import BaseSchema, ResponseSchema
from app.schemas.categoria import CategoriaSimple


# ========== Request Schemas ==========

class GastoBase(BaseSchema):
    """Schema base de Gasto"""
    categoria_id: int = Field(..., gt=0, description="ID de la categoría")
    titulo: str = Field(..., min_length=1, max_length=255, description="Título del gasto")
    descripcion: Optional[str] = Field(None, description="Descripción detallada")
    importe: Decimal = Field(..., gt=0, description="Monto del gasto")
    fecha: date = Field(..., description="Fecha del gasto")
    metodo_pago: str = Field(..., description="Método de pago: efectivo, tc, td")
    ubicacion: Optional[str] = Field(None, max_length=255, description="Ubicación del gasto")
    
    @field_validator('metodo_pago')
    @classmethod
    def validate_metodo_pago(cls, v: str) -> str:
        allowed = ['efectivo', 'tc', 'td']
        if v not in allowed:
            raise ValueError(f'metodo_pago debe ser uno de: {", ".join(allowed)}')
        return v
    
    @field_validator('importe')
    @classmethod
    def validate_importe(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError('El importe debe ser mayor a 0')
        return round(v, 2)


class GastoCreate(GastoBase):
    """Schema para crear gasto"""
    cuenta_por_pagar_id: Optional[int] = Field(None, description="ID de cuenta por pagar asociada")


class GastoUpdate(BaseSchema):
    """Schema para actualizar gasto"""
    categoria_id: Optional[int] = Field(None, gt=0)
    titulo: Optional[str] = Field(None, min_length=1, max_length=255)
    descripcion: Optional[str] = None
    importe: Optional[Decimal] = Field(None, gt=0)
    fecha: Optional[date] = None
    metodo_pago: Optional[str] = None
    ubicacion: Optional[str] = Field(None, max_length=255)


# ========== Response Schemas ==========

class GastoResponse(ResponseSchema):
    """Schema de respuesta de Gasto"""
    uuid: UUID
    usuario_id: int
    categoria_id: int
    cuenta_por_pagar_id: Optional[int]
    gasto_recurrente_id: Optional[int]
    titulo: str
    descripcion: Optional[str]
    importe: Decimal
    fecha: date
    metodo_pago: str
    ubicacion: Optional[str]
    es_recurrente: bool


class GastoWithCategoria(GastoResponse):
    """Gasto con información de categoría"""
    categoria: CategoriaSimple


class GastoSimple(BaseSchema):
    """Schema simplificado de Gasto"""
    id: int
    uuid: UUID
    titulo: str
    importe: Decimal
    fecha: date
    categoria_id: int
    metodo_pago: str


# ========== Filter Schemas ==========

class GastoFilter(BaseSchema):
    """Filtros para listar gastos"""
    categoria_id: Optional[int] = None
    metodo_pago: Optional[str] = None
    fecha_desde: Optional[date] = None
    fecha_hasta: Optional[date] = None
    importe_min: Optional[Decimal] = None
    importe_max: Optional[Decimal] = None
    es_recurrente: Optional[bool] = None
    search: Optional[str] = Field(None, description="Buscar en título, descripción o ubicación")


# ========== Stats Schemas ==========

class GastoStats(BaseSchema):
    """Estadísticas de gastos"""
    total_gastos: int
    monto_total: Decimal
    promedio: Decimal
    gasto_mayor: Decimal
    gasto_menor: Decimal
    por_metodo_pago: dict


class GastoPorCategoria(BaseSchema):
    """Gastos agrupados por categoría"""
    categoria_id: int
    categoria_nombre: str
    color: Optional[str]
    total_gastos: int
    monto_total: Decimal
    porcentaje: float