"""
Schemas de Pydantic
Exportar todos los schemas
"""
# Base
from app.schemas.base import BaseSchema, ResponseSchema, TimestampSchema



# Auth
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    RefreshTokenRequest,
    TokenResponse,
    LoginResponse,
    RegisterResponse,
    TokenPayload,
)

# Usuario
from app.schemas.usuario import (
    UsuarioBase,
    UsuarioCreate,
    UsuarioUpdate,
    UsuarioChangePassword,
    UsuarioResponse,
    UsuarioSimple,
    UsuarioStats,
)

# Categoría
from app.schemas.categoria import (
    CategoriaBase,
    CategoriaCreate,
    CategoriaUpdate,
    CategoriaResponse,
    CategoriaSimple,
    CategoriaWithStats,
)

# Ingreso
from app.schemas.ingreso import (
    IngresoBase,
    IngresoCreate,
    IngresoUpdate,
    IngresoResponse,
    IngresoWithCategoria,
    IngresoSimple,
    IngresoFilter,
    IngresoStats,
)

# Gasto
from app.schemas.gasto import (
    GastoBase,
    GastoCreate,
    GastoUpdate,
    GastoResponse,
    GastoWithCategoria,
    GastoSimple,
    GastoFilter,
    GastoStats,
    GastoPorCategoria,
)

# Gasto Recurrente
from app.schemas.gasto_recurrente import (
    GastoRecurrenteBase,
    GastoRecurrenteCreate,
    GastoRecurrenteUpdate,
    GastoRecurrenteResponse,
)

# Cuenta Por Pagar
from app.schemas.cuenta_por_pagar import (
    CuentaPorPagarBase,
    CuentaPorPagarCreate,
    CuentaPorPagarUpdate,
    CuentaPorPagarPagar,
    CuentaPorPagarResponse,
    CuentaPorPagarWithCategoria,
    CuentaPorPagarFilter,
)

__all__ = [
    # Base
    "BaseSchema",
    "ResponseSchema",
    "TimestampSchema",
    # Auth
    "LoginRequest",
    "RegisterRequest",
    "RefreshTokenRequest",
    "TokenResponse",
    "LoginResponse",
    "RegisterResponse",
    "TokenPayload",
    # Usuario
    "UsuarioBase",
    "UsuarioCreate",
    "UsuarioUpdate",
    "UsuarioChangePassword",
    "UsuarioResponse",
    "UsuarioSimple",
    "UsuarioStats",
    # Categoría
    "CategoriaBase",
    "CategoriaCreate",
    "CategoriaUpdate",
    "CategoriaResponse",
    "CategoriaSimple",
    "CategoriaWithStats",
    # Ingreso
    "IngresoBase",
    "IngresoCreate",
    "IngresoUpdate",
    "IngresoResponse",
    "IngresoWithCategoria",
    "IngresoSimple",
    "IngresoFilter",
    "IngresoStats",
    # Gasto
    "GastoBase",
    "GastoCreate",
    "GastoUpdate",
    "GastoResponse",
    "GastoWithCategoria",
    "GastoSimple",
    "GastoFilter",
    "GastoStats",
    "GastoPorCategoria",
    # Gasto Recurrente
    "GastoRecurrenteBase",
    "GastoRecurrenteCreate",
    "GastoRecurrenteUpdate",
    "GastoRecurrenteResponse",
    # Cuenta Por Pagar
    "CuentaPorPagarBase",
    "CuentaPorPagarCreate",
    "CuentaPorPagarUpdate",
    "CuentaPorPagarPagar",
    "CuentaPorPagarResponse",
    "CuentaPorPagarWithCategoria",
    "CuentaPorPagarFilter",
]