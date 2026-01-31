"""
Modelo de Ingreso
"""
from sqlalchemy import Column, Integer, String, Numeric, Date, Text, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID, JSONB, VECTOR
from sqlalchemy.orm import relationship
import uuid

from app.models.base import BaseModel


class Ingreso(BaseModel):
    """
    Modelo de Ingreso - Dinero que entra
    """
    __tablename__ = "ingresos"
    
    # Campos principales
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(UUID(as_uuid=True), default=uuid.uuid4, unique=True, nullable=False)
    
    # Relaciones
    usuario_id = Column(
        Integer,
        ForeignKey("usuarios.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    categoria_id = Column(
        Integer,
        ForeignKey("categorias.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )
    
    # Información del ingreso
    titulo = Column(String(255), nullable=False)
    descripcion = Column(Text)
    importe = Column(Numeric(12, 2), nullable=False)  # Hasta 9,999,999,999.99
    fecha = Column(Date, nullable=False, index=True)
    
    # Método de pago
    metodo_pago = Column(
        String(20),
        nullable=False
    )  # 'efectivo', 'transferencia', 'tc', 'td'
    
    # Tipo de ingreso
    tipo_ingreso = Column(
        String(20),
        nullable=False
    )  # 'nomina' o 'otro'
    
    subcategoria = Column(String(100))  # negocio, ecommerce, freelance, etc.
    
    # Metadata para IA
    metadata_ia = Column(JSONB, default={})
    embedding = Column(VECTOR(1536))
    
    # ========== Relaciones ==========
    usuario = relationship("Usuario", backref="ingresos")
    categoria = relationship("Categoria", backref="ingresos")
    
    # ========== Índices ==========
    __table_args__ = (
        Index('idx_ingresos_usuario_fecha', 'usuario_id', 'fecha'),
        Index('idx_ingresos_categoria', 'categoria_id'),
        Index('idx_ingresos_fecha', 'fecha'),
    )
    
    def __repr__(self):
        return f"<Ingreso(id={self.id}, titulo={self.titulo}, importe=${self.importe})>"