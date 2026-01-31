"""
Schemas base de Pydantic
Clases base para todos los schemas
"""
from datetime import datetime #para serializar objetos datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

#clase abstracta (molde -moldes)
class BaseSchema(BaseModel):
    """
    Schema base con configuración común
    """
    model_config = ConfigDict( #confguracion central 
        from_attributes=True,  # Pydantic permite leer atributos de cualquier objeto 
        populate_by_name=True, #permite usar alias de campo
        str_strip_whitespace=True, # limpia los espacios en blanco al principio o final 
        use_enum_values=True, #convierte enums automaticamente
    )


class TimestampSchema(BaseSchema): #hereda la config de baseschema 
    """
    Schema con campos de timestamp
    """
    created_at: datetime
    updated_at: datetime


class ResponseSchema(TimestampSchema):
    """
    Schema base para responses (incluye id y timestamps like created_at and update_at) 
    """
    id: int