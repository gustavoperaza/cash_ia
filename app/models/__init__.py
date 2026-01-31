
"""
Modelos de SQLAlchemy
Importar todos los modelos aquí para que Alembic los detecte
"""
from app.models.base import Base
from app.models.usuario import Usuario
from app.models.categoria import Categoria
from app.models.ingreso import Ingreso

# Exportar todos los modelos
__all__ = [
    "Base",
    "Usuario",
    "Categoria",
    "Ingreso",
]