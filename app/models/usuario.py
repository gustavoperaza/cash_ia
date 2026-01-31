"""
Modelo Usuario
"""
from sqlalchemy import Column, String, Boolean, Text
from app.models.base import BaseModel   # ⬅️ heredamos de Base (UUID + timestamps)


class Usuario(BaseModel):
    """Usuario del sistema (hereda UUID, created_at, updated_at)"""

    # --- datos personales ---
    nombre = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    telefono = Column(String(20))
    direccion = Column(Text)

    # --- cuenta ---
    tipo_usuario = Column(String(20), default="personal", nullable=False)  # personal | pyme
    avatar_url = Column(Text)

    # --- estado ---
    activo = Column(Boolean, default=True, nullable=False)
    email_verificado = Column(Boolean, default=False, nullable=False)

    # --- último login (opcional) ---
    ultimo_login = Column(String(50))  # ISO-string o lo manejás en lógica

    def __repr__(self):
        return f"<Usuario {self.id} email={self.email} nombre={self.nombre}>"