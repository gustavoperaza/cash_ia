"""
Schemas de Gasto Recurrente
"""
from datetime import date
from decimal import Decimal
from typing import Optional
from uuid import UUID
from pydantic import Field, field_validator
from app.schemas.base import BaseSchema, ResponseSchema


class GastoRecurrenteBase(BaseSchema):
    """Schema base de Gasto Recurrente"""
    categoria_id: int = Field(..., gt=0)
    nombre: str = Field(..., min_length=1, max_length=255)
    descripcion: Optional[str] = None
    importe_estimado: Decimal = Field(..., gt=0)
    metodo_pago: str
    frecuencia: str
    dia_pago: Optional[int] = Field(None, ge=1, le=31)
    fecha_inicio: date
    fecha_fin: Optional[date] = None
    tipo_gasto: str
    numero_cuenta: Optional[str] = Field(None, max_length=100)
    proveedor: Optional[str] = Field(None, max_length=255)
    enviar_recordatorio: bool = True
    dias_anticipacion: int = Field(default=3, ge=0, le=30)
    
    @field_validator('frecuencia')
    @classmethod
    def validate_frecuencia(cls, v: str) -> str:
        allowed = ['diaria', 'semanal', 'quincenal', 'mensual', 'bimestral', 'trimestral', 'anual']
        if v not in allowed:
            raise ValueError(f'frecuencia debe ser: {", ".join(allowed)}')
        return v
    
    @field_validator('tipo_gasto')
    @classmethod
    def validate_tipo_gasto(cls, v: str) -> str:
        allowed = ['servicio_basico', 'tarjeta_credito', 'suscripcion', 'renta', 'prestamo', 'otro']
        if v not in allowed:
            raise ValueError(f'tipo_gasto debe ser: {", ".join(allowed)}')
        return v


class GastoRecurrenteCreate(GastoRecurrenteBase):
    """Schema para crear gasto recurrente"""
    pass


class GastoRecurrenteUpdate(BaseSchema):
    """Schema para actualizar gasto recurrente"""
    nombre: Optional[str] = Field(None, min_length=1, max_length=255)
    descripcion: Optional[str] = None
    importe_estimado: Optional[Decimal] = Field(None, gt=0)
    dia_pago: Optional[int] = Field(None, ge=1, le=31)
    fecha_fin: Optional[date] = None
    activo: Optional[bool] = None
    enviar_recordatorio: Optional[bool] = None
    dias_anticipacion: Optional[int] = Field(None, ge=0, le=30)


class GastoRecurrenteResponse(ResponseSchema):
    """Schema de respuesta de Gasto Recurrente"""
    uuid: UUID
    usuario_id: int
    categoria_id: int
    nombre: str
    descripcion: Optional[str]
    importe_estimado: Decimal
    metodo_pago: str
    frecuencia: str
    dia_pago: Optional[int]
    fecha_inicio: date
    fecha_fin: Optional[date]
    activo: bool
    tipo_gasto: str
    numero_cuenta: Optional[str]
    proveedor: Optional[str]
    enviar_recordatorio: bool
    dias_anticipacion: int