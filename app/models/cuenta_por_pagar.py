"""
Modelo de Cuenta Por Pagar
Representa una obligación de pago específica
"""
from sqlalchemy import Column, String, Numeric, Date, Text, ForeignKey, Boolean, Integer, Index
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from app.models.base import BaseModel


class CuentaPorPagar(BaseModel):
    """
    Modelo de Cuenta Por Pagar - Obligación pendiente de pago.
    Puede ser generada automáticamente desde un gasto recurrente o creada manualmente.
    """
    __tablename__ = "cuentas_por_pagar"

    # Relaciones
    usuario_id = Column(
        UUID(as_uuid=True),
        ForeignKey("usuarios.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    gasto_recurrente_id = Column(
        UUID(as_uuid=True),
        ForeignKey("gastos_recurrentes.id", ondelete="SET NULL"),
        nullable=True
    )

    categoria_id = Column(
        UUID(as_uuid=True),
        ForeignKey("categorias.id", ondelete="RESTRICT"),
        nullable=False
    )

    gasto_id = Column(
        UUID(as_uuid=True),
        ForeignKey("gastos.id", ondelete="SET NULL"),
        nullable=True
    )

    # Información general
    nombre = Column(String(255), nullable=False)
    descripcion = Column(Text)

    # Monto
    importe = Column(Numeric(12, 2), nullable=False)
    importe_pagado = Column(Numeric(12, 2), nullable=False, default=0.00)

    # Fechas
    fecha_vencimiento = Column(Date, nullable=False, index=True)
    fecha_corte = Column(Date)
    fecha_pago = Column(Date)

    # Método de pago
    metodo_pago = Column(String(20), nullable=False)  # 'efectivo', 'tc', 'td'

    # Estado
    estado = Column(
        String(20),
        default='pendiente',
        nullable=False,
        index=True
    )  # 'pendiente', 'pagada', 'vencida', 'parcial'

    # Información adicional (TC)
    numero_tarjeta_ultimos4 = Column(String(4))
    banco = Column(String(100))

    # Recordatorios
    recordatorio_enviado = Column(Boolean, default=False, nullable=False)
    fecha_recordatorio = Column(Date)

    # Notas
    notas = Column(Text)

    # IA
    metadata_ia = Column(JSONB, default={})

    # Relaciones ORM
    usuario = relationship("Usuario", backref="cuentas_por_pagar")
    gasto_recurrente = relationship("GastoRecurrente", backref="cuentas_por_pagar")
    categoria = relationship("Categoria", backref="cuentas_por_pagar")

    gasto = relationship("Gasto", back_populates="cuenta_por_pagar", uselist=False)

    # Índices
    __table_args__ = (
        Index('idx_cpp_usuario_estado', 'usuario_id', 'estado'),
        Index('idx_cpp_vencimiento', 'fecha_vencimiento'),
        Index('idx_cpp_estado', 'estado'),
        Index('idx_cpp_gasto_rec', 'gasto_recurrente_id'),
    )

    def __repr__(self):
        return f"<CuentaPorPagar(id={self.id}, nombre={self.nombre}, importe=${self.importe}, estado={self.estado})>"

    @property
    def dias_para_vencimiento(self) -> int:
        """Calcula días hasta el vencimiento"""
        from datetime import date
        if self.estado == 'pagada':
            return 0
        delta = self.fecha_vencimiento - date.today()
        return delta.days

    @property
    def esta_vencida(self) -> bool:
        """Verifica si la cuenta está vencida"""
        return self.dias_para_vencimiento < 0 and self.estado != 'pagada'

    @property
    def es_urgente(self) -> bool:
        """Determina si el pago es urgente (≤ 5 días)"""
        return 0 <= self.dias_para_vencimiento <= 5 and self.estado == 'pendiente'
