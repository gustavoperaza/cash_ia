from sqlalchemy import (
    Column, String, Numeric, Date, Text, ForeignKey,
    Boolean, Index
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector

from app.models.base import BaseModel


class Gasto(BaseModel):
    __tablename__ = "gastos"

    # ============================
    # Relaciones (UUID)
    # ============================
    usuario_id = Column(
        UUID(as_uuid=True),
        ForeignKey("usuarios.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    categoria_id = Column(
        UUID(as_uuid=True),
        ForeignKey("categorias.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    cuenta_por_pagar_id = Column(
        UUID(as_uuid=True),
        ForeignKey("cuentas_por_pagar.id", ondelete="SET NULL"),
        nullable=True
    )

    gasto_recurrente_id = Column(
        UUID(as_uuid=True),
        ForeignKey("gastos_recurrentes.id", ondelete="SET NULL"),
        nullable=True
    )

    # ============================
    # Información del gasto
    # ============================
    titulo = Column(String(255), nullable=False)
    descripcion = Column(Text)
    importe = Column(Numeric(12, 2), nullable=False)
    fecha = Column(Date, nullable=False, index=True)

    metodo_pago = Column(String(20), nullable=False)  # efectivo, tc, transferencia…

    ubicacion = Column(String(255))
    es_recurrente = Column(Boolean, default=False, nullable=False)

    # ============================
    # IA
    # ============================
    metadata_ia = Column(JSONB, default={})
    embedding = Column(Vector(1536))

    categoria_sugerida_ia = Column(
        UUID(as_uuid=True),
        ForeignKey("categorias.id", ondelete="SET NULL"),
        nullable=True
    )
    confianza_categoria = Column(Numeric(3, 2))

    # ============================
    # Relaciones ORM
    # ============================
    usuario = relationship("Usuario", backref="gastos")
    categoria = relationship("Categoria", backref="gastos")
    cuenta_por_pagar = relationship("CuentaPorPagar", back_populates="gasto", uselist=False)
    gasto_recurrente = relationship("GastoRecurrente", backref="gastos_generados")

    # ============================
    # Índices
    # ============================
    __table_args__ = (
        Index('idx_gastos_usuario_fecha', 'usuario_id', 'fecha'),
        Index('idx_gastos_categoria', 'categoria_id'),
        Index('idx_gastos_metodo_pago', 'metodo_pago'),
        Index('idx_gastos_cpp', 'cuenta_por_pagar_id'),
        Index('idx_gastos_recurrente', 'gasto_recurrente_id'),
    )

    def __repr__(self):
        return f"<Gasto(id={self.id}, titulo={self.titulo}, importe=${self.importe})>"
