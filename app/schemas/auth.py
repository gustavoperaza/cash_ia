"""
Schemas de Autenticación
"""
from typing import Optional
from pydantic import EmailStr, Field
from app.schemas.base import BaseSchema
from app.schemas.usuario import UsuarioResponse


# ========== Request Schemas ==========

class LoginRequest(BaseSchema):
    """Schema para login"""
    email: EmailStr = Field(..., description="Email del usuario")
    password: str = Field(..., description="Contraseña del usuario")


class RegisterRequest(BaseSchema):
    """Schema para registro"""
    nombre: str = Field(..., min_length=2, max_length=255, description="Nombre completo")
    email: EmailStr = Field(..., description="Email único")
    password: str = Field(..., min_length=8, description="Contraseña")
    password_confirmacion: str = Field(..., description="Confirmación de contraseña")
    telefono: Optional[str] = Field(None, max_length=20)
    tipo_usuario: str = Field(default="personal", description="Tipo de cuenta")


class RefreshTokenRequest(BaseSchema):
    """Schema para refresh token"""
    refresh_token: str = Field(..., description="Refresh token")


# ========== Response Schemas ==========

class TokenResponse(BaseSchema):
    """Schema de respuesta con tokens"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int  # segundos


class LoginResponse(BaseSchema):
    """Schema de respuesta de login"""
    user: UsuarioResponse
    tokens: TokenResponse
    message: str = "Login exitoso"


class RegisterResponse(BaseSchema):
    """Schema de respuesta de registro"""
    user: UsuarioResponse
    tokens: TokenResponse
    message: str = "Usuario registrado exitosamente"


# ========== Token Payload ==========

class TokenPayload(BaseSchema):
    """Payload del JWT token"""
    sub: int  # user_id
    email: str
    exp: int  # expiration
    type: str  # "access" o "refresh"