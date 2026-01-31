"""
Modelos de SQLAlchemy
Importar todos los modelos aquí para que Alembic los detecte
"""
from app.models.base import Base, BaseModel
from app.models.usuario import Usuario
from app.models.categoria import Categoria
from app.models.ingreso import Ingreso
from app.models.gasto import Gasto
from app.models.gasto_recurrente import GastoRecurrente
from app.models.cuenta_por_pagar import CuentaPorPagar
from app.models.recordatorio import Recordatorio

# Exportar todos los modelos
__all__ = [
    "Base",
    "BaseModel",
    "Usuario",
    "Categoria",
    "Ingreso",
    "Gasto",
    "GastoRecurrente",
    "CuentaPorPagar",
    "Recordatorio",
]