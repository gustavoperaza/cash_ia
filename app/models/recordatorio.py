import uuid
from sqlalchemy import Column, String, Integer, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from app.models.base import BaseModel


class Recordatorio(BaseModel):
    """
    Tabla de recordatorios vinculados a cuentas por pagar.
    Usa UUID heredado de BaseModel.
    """
    __tablename__ = "recordatorios"  # necesario porque BaseModel generaría "recordatorioses"

    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    cuenta_por_pagar_id = Column(UUID(as_uuid=True), ForeignKey("cuentas_por_pagar.id", ondelete="CASCADE"), nullable=False)

    tipo_notificacion = Column(String(20), nullable=False)
    fecha_programada = Column(DateTime(timezone=True), nullable=False)

    enviado = Column(Boolean, default=False, nullable=False)
    fecha_envio = Column(DateTime(timezone=True), nullable=True)

    intento_numero = Column(Integer, nullable=False, default=0)
    error_mensaje = Column(Text, nullable=True)

    # relaciones
    usuario = relationship("Usuario", back_populates="recordatorios")
    cuenta = relationship("CuentaPorPagar", back_populates="recordatorios")
