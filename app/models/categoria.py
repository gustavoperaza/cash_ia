"""
Modelo de Categoría
"""
from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey, Index , UUID
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Categoria(BaseModel):
    """
    Modelo de Categoría para ingresos y gastos
    Puede ser predeterminada o personalizada por usuario
    """
    __tablename__ = "categorias"
    
    # Campos principales
    #id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(
        UUID(as_uuid=True),
        ForeignKey("usuarios.id", ondelete="CASCADE"),
        nullable=True  # NULL para categorías predeterminadas 
    )
    
    # Información de categoría
    nombre = Column(String(100), nullable=False) #nombre visible de la categoria
    tipo = Column(String(20), nullable=False)  # semantica de la categoria'ingreso' o 'gasto'
    icono = Column(String(50))  # Nombre del icono (lucide-react) 
    color = Column(String(20))  # Código de color hex
    descripcion = Column(Text)   #metadato de UI
    
    # Estado
    es_predeterminada = Column(Boolean, default=False, nullable=False) #marca si la categoria viene incluida por defecto en la app
    activa = Column(Boolean, default=True, nullable=False) #permite “desactivar” una categoría sin borrarla; útil para no romper historiales.
    
    # IA: Embedding para auto-categorización
    embedding = Column(Vector(1536))  # OpenAI ada-002 = 1536 dimensiones
    
    # ========== Relaciones ==========
    usuario = relationship("Usuario", backref="categorias") #permite acceder a categoria.usuario y a usuario.categorias. backref crea una relación en el lado inverso automáticamente.
    # ingresos = relationship("Ingreso", back_populates="categoria")
    # gastos = relationship("Gasto", back_populates="categoria")
    
    # ========== Índices ==========
    __table_args__ = (
        Index('idx_categorias_usuario', 'usuario_id'),
        Index('idx_categorias_tipo', 'tipo'),
        Index('idx_categorias_activa', 'activa'),
    )
    """Motivación:

usuario_id — consultas frecuentes: "obtener categorías del usuario X" → índice obligatorio para rendimiento.

tipo — filtrar por tipo (ingreso/gasto) para construir formularios donde solo muestres categorías de gastos o ingresos.

activa — filtrar categorías activas para UI (no mostrar inactivas)."""
    def __repr__(self):
        return f"<Categoria(id={self.id}, nombre={self.nombre}, tipo={self.tipo})>"