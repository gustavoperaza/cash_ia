"""
Base Model para todos los modelos de SQLAlchemy
Incluye campos comunes y métodos útiles
"""
from datetime import datetime
from sqlalchemy import Column, TIMESTAMP, func
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.core.database import Base  # Este es el declarative_base real


class BaseModel(Base):
    """
    Clase base abstracta para todos los modelos
    Incluye campos de auditoría automáticos
    """
    __abstract__ = True

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False
     )

    created_at = Column(
        TIMESTAMP(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at = Column(
        TIMESTAMP(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    @declared_attr
    def __tablename__(cls) -> str:
        import re
        name = cls.__name__
        name = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        name = re.sub('([a-z0-9])([A-Z])', r'\1_\2', name).lower()
        if name.endswith('s'):
            return name + 'es'
        elif name.endswith('y'):
            return name[:-1] + 'ies'
        else:
            return name + 's'

    def dict(self) -> dict:
        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
        }

    def __repr__(self) -> str:
        attrs = ', '.join(
            f"{col.name}={getattr(self, col.name)}"
            for col in self.__table__.columns
            if col.name in ['id', 'nombre', 'email', 'titulo']
        )
        return f"<{self.__class__.__name__}({attrs})>"
