"""
Schemas de Cuenta Por Pagar
"""
from datetime import date
from decimal import Decimal
from typing import Optional
from uuid import UUID
from pydantic import Field, field_validator
from app.schemas.base import BaseSchema, ResponseSchema
from app.schemas.categoria import CategoriaSimple


class CuentaPorPagarBase(BaseSchema):
    """Schema base de Cuenta Por Pagar"""
    categoria_id: int = Field(..., gt=0)
    nombre: str = Field(..., min_length=1, max_length=255)
    descripcion: Optional[str] = None
    importe: Decimal = Field(..., gt=0)
    fecha_vencimiento: date
    fecha_corte: Optional[date] = None
    metodo_pago: str
    numero_tarjeta_ultimos4: Optional[str] = Field(None, max_length=4, min_length=4)
    banco: Optional[str] = Field(None, max_length=100)
    notas: Optional[str] = None
    
    @field_validator('metodo_pago')
    @classmethod
    def validate_metodo_pago(cls, v: str) -> str:
        if v not in ['efectivo', 'tc', 'td']:
            raise ValueError('metodo_pago debe ser: efectivo, tc o td')
        return v


class CuentaPorPagarCreate(CuentaPorPagarBase):
    """Schema para crear cuenta por pagar"""
    gasto_recurrente_id: Optional[int] = None


class CuentaPorPagarUpdate(BaseSchema):
    """Schema para actualizar cuenta por pagar"""
    nombre: Optional[str] = Field(None, min_length=1, max_length=255)
    descripcion: Optional[str] = None
    importe: Optional[Decimal] = Field(None, gt=0)
    fecha_vencimiento: Optional[date] = None
    notas: Optional[str] = None


class CuentaPorPagarPagar(BaseSchema):
    """Schema para registrar pago de cuenta"""
    importe_pago: Decimal = Field(..., gt=0, description="Monto a pagar")
    fecha_pago: date = Field(default_factory=date.today, description="Fecha del pago")
    notas: Optional[str] = Field(None, description="Notas del pago")


class CuentaPorPagarResponse(ResponseSchema):
    """Schema de respuesta de Cuenta Por Pagar"""
    uuid: UUID
    usuario_id: int
    gasto_recurrente_id: Optional[int]
    categoria_id: int
    nombre: str
    descripcion: Optional[str]
    importe: Decimal
    importe_pagado: Decimal
    fecha_vencimiento: date
    fecha_corte: Optional[date]
    fecha_pago: Optional[date]
    metodo_pago: str
    estado: str
    numero_tarjeta_ultimos4: Optional[str]
    banco: Optional[str]
    recordatorio_enviado: bool
    fecha_recordatorio: Optional[date]
    gasto_id: Optional[int]
    notas: Optional[str]


class CuentaPorPagarWithCategoria(CuentaPorPagarResponse):
    """Cuenta por pagar con categoría"""
    categoria: CategoriaSimple


class CuentaPorPagarFilter(BaseSchema):
    """Filtros para cuentas por pagar"""
    estado: Optional[str] = None
    metodo_pago: Optional[str] = None
    fecha_vencimiento_desde: Optional[date] = None
    fecha_vencimiento_hasta: Optional[date] = None
    solo_urgentes: bool = False
    solo_vencidas: bool = False