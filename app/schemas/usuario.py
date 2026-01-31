"""
Schemas de Usuario
"""
from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import EmailStr, Field, field_validator
from app.schemas.base import BaseSchema, ResponseSchema


# ========== Request Schemas ==========

class UsuarioBase(BaseSchema):
    """Schema base de Usuario"""
    nombre: str = Field(..., min_length=2, max_length=255, description="Nombre completo")
    email: EmailStr = Field(..., description="Email único del usuario")
    telefono: Optional[str] = Field(None, max_length=20, description="Teléfono de contacto")
    direccion: Optional[str] = Field(None, description="Dirección del usuario")
    tipo_usuario: str = Field(default="personal", description="Tipo de cuenta")
    
    @field_validator('tipo_usuario')
    @classmethod
    def validate_tipo_usuario(cls, v: str) -> str:
        if v not in ['personal', 'pyme']:
            raise ValueError('tipo_usuario debe ser "personal" o "pyme"')
        return v


class UsuarioCreate(UsuarioBase):
    """Schema para crear usuario"""
    password: str = Field(..., min_length=8, max_length=100, description="Contraseña del usuario")
    
    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        """Validar fortaleza de contraseña"""
        if len(v) < 8:
            raise ValueError('La contraseña debe tener al menos 8 caracteres')
        if not any(char.isdigit() for char in v):
            raise ValueError('La contraseña debe contener al menos un número')
        if not any(char.isupper() for char in v):
            raise ValueError('La contraseña debe contener al menos una mayúscula')
        if not any(char.islower() for char in v):
            raise ValueError('La contraseña debe contener al menos una minúscula')
        return v


class UsuarioUpdate(BaseSchema):
    """Schema para actualizar usuario (todos los campos opcionales)"""
    nombre: Optional[str] = Field(None, min_length=2, max_length=255)
    telefono: Optional[str] = Field(None, max_length=20)
    direccion: Optional[str] = None
    avatar_url: Optional[str] = None


class UsuarioChangePassword(BaseSchema):
    """Schema para cambiar contraseña"""
    password_actual: str = Field(..., description="Contraseña actual")
    password_nueva: str = Field(..., min_length=8, description="Nueva contraseña")
    password_confirmacion: str = Field(..., description="Confirmación de nueva contraseña")
    
    @field_validator('password_nueva')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError('La contraseña debe tener al menos 8 caracteres')
        if not any(char.isdigit() for char in v):
            raise ValueError('La contraseña debe contener al menos un número')
        if not any(char.isupper() for char in v):
            raise ValueError('La contraseña debe contener al menos una mayúscula')
        return v


# ========== Response Schemas ==========

class UsuarioResponse(ResponseSchema):
    """Schema de respuesta de Usuario (sin password)"""
    uuid: UUID
    nombre: str
    email: EmailStr
    telefono: Optional[str]
    direccion: Optional[str]
    tipo_usuario: str
    avatar_url: Optional[str]
    activo: bool
    email_verificado: bool
    fecha_registro: datetime
    ultimo_login: Optional[datetime]


class UsuarioSimple(BaseSchema):
    """Schema simplificado de Usuario (para relaciones)"""
    id: int
    uuid: UUID
    nombre: str
    email: EmailStr


# ========== Otros Schemas ==========

class UsuarioStats(BaseSchema):
    """Estadísticas del usuario"""
    total_ingresos: int
    total_gastos: int
    total_categorias: int
    total_cuentas_por_pagar: int
    balance_actual: float