"""
Modelo de Gasto Recurrente (Template)
Define gastos que se repiten periódicamente
"""
from sqlalchemy import Column, String, Numeric, Date, Text, ForeignKey, Boolean, Integer, Index
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class GastoRecurrente(BaseModel):
    """
    Modelo de Gasto Recurrente - Plantilla para gastos periódicos.
    Se usa para generar automáticamente gastos y cuentas por pagar.
    """
    __tablename__ = "gastos_recurrentes"

    # Relaciones
    usuario_id = Column(
        UUID(as_uuid=True),
        ForeignKey("usuarios.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    categoria_id = Column(
        UUID(as_uuid=True),
        ForeignKey("categorias.id", ondelete="RESTRICT"),
        nullable=False
    )

    # Información del gasto recurrente
    nombre = Column(String(255), nullable=False)
    descripcion = Column(Text)
    importe_estimado = Column(Numeric(12, 2), nullable=False)

    # Método de pago
    metodo_pago = Column(String(20), nullable=False)

    # Configuración de recurrencia
    frecuencia = Column(String(20), nullable=False)  
    # valores válidos:
    # diaria, semanal, quincenal, mensual, bimestral, trimestral, anual

    dia_pago = Column(Integer)  # día del mes o día de semana
    fecha_inicio = Column(Date, nullable=False)
    fecha_fin = Column(Date)

    # Estado
    activo = Column(Boolean, default=True, nullable=False)

    # Tipo de gasto
    tipo_gasto = Column(String(30), nullable=False)

    # Información adicional
    numero_cuenta = Column(String(100))
    proveedor = Column(String(255))

    # Recordatorios
    enviar_recordatorio = Column(Boolean, default=True, nullable=False)
    dias_anticipacion = Column(Integer, default=3)

    # IA
    metadata_ia = Column(JSONB, default={})

    # Relaciones
    usuario = relationship("Usuario", backref="gastos_recurrentes")
    categoria = relationship("Categoria", backref="gastos_recurrentes")
    # gastos_generados lo define Gasto
    # cuentas_por_pagar lo define CuentaPorPagar

    # Índices
    __table_args__ = (
        Index('idx_gastos_rec_usuario', 'usuario_id'),
        Index('idx_gastos_rec_activo', 'activo'),
        Index('idx_gastos_rec_frecuencia', 'frecuencia'),
        Index('idx_gastos_rec_tipo', 'tipo_gasto'),
    )

    def __repr__(self):
        return f"<GastoRecurrente(id={self.id}, nombre={self.nombre}, frecuencia={self.frecuencia})>"
