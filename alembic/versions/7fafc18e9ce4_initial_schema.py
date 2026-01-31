"""Initial schema

Revision ID: 7fafc18e9ce4
Revises:
Create Date: 2025-11-09 17:05:02.395548
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
import pgvector

# revision identifiers, used by Alembic.
revision: str = '7fafc18e9ce4'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # === 1) Usuarios ===
    op.create_table(
        'usuarios',
        sa.Column('nombre', sa.String(length=255), nullable=False),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('telefono', sa.String(length=20), nullable=True),
        sa.Column('direccion', sa.Text(), nullable=True),
        sa.Column('tipo_usuario', sa.String(length=20), nullable=False),
        sa.Column('avatar_url', sa.Text(), nullable=True),
        sa.Column('activo', sa.Boolean(), nullable=False),
        sa.Column('email_verificado', sa.Boolean(), nullable=False),
        sa.Column('ultimo_login', sa.String(length=50), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )
    op.create_index(op.f('ix_usuarios_email'), 'usuarios', ['email'], unique=True)

    # === 2) Categorías ===
    op.create_table(
        'categorias',
        sa.Column('usuario_id', sa.UUID(), nullable=True),
        sa.Column('nombre', sa.String(length=100), nullable=False),
        sa.Column('tipo', sa.String(length=20), nullable=False),
        sa.Column('icono', sa.String(length=50), nullable=True),
        sa.Column('color', sa.String(length=20), nullable=True),
        sa.Column('descripcion', sa.Text(), nullable=True),
        sa.Column('es_predeterminada', sa.Boolean(), nullable=False),
        sa.Column('activa', sa.Boolean(), nullable=False),
        sa.Column('embedding', pgvector.sqlalchemy.Vector(dim=1536), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )
    op.create_index('idx_categorias_activa', 'categorias', ['activa'], unique=False)
    op.create_index('idx_categorias_tipo', 'categorias', ['tipo'], unique=False)
    op.create_index('idx_categorias_usuario', 'categorias', ['usuario_id'], unique=False)

    # === 3) Gastos Recurrentes ===
    op.create_table(
        'gastos_recurrentes',
        sa.Column('usuario_id', sa.UUID(), nullable=False),
        sa.Column('categoria_id', sa.UUID(), nullable=False),
        sa.Column('nombre', sa.String(length=255), nullable=False),
        sa.Column('descripcion', sa.Text(), nullable=True),
        sa.Column('importe_estimado', sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column('metodo_pago', sa.String(length=20), nullable=False),
        sa.Column('frecuencia', sa.String(length=20), nullable=False),
        sa.Column('dia_pago', sa.Integer(), nullable=True),
        sa.Column('fecha_inicio', sa.Date(), nullable=False),
        sa.Column('fecha_fin', sa.Date(), nullable=True),
        sa.Column('activo', sa.Boolean(), nullable=False),
        sa.Column('tipo_gasto', sa.String(length=30), nullable=False),
        sa.Column('numero_cuenta', sa.String(length=100), nullable=True),
        sa.Column('proveedor', sa.String(length=255), nullable=True),
        sa.Column('enviar_recordatorio', sa.Boolean(), nullable=False),
        sa.Column('dias_anticipacion', sa.Integer(), nullable=True),
        sa.Column('metadata_ia', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['categoria_id'], ['categorias.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )
    op.create_index('idx_gastos_rec_activo', 'gastos_recurrentes', ['activo'], unique=False)
    op.create_index('idx_gastos_rec_frecuencia', 'gastos_recurrentes', ['frecuencia'], unique=False)
    op.create_index('idx_gastos_rec_tipo', 'gastos_recurrentes', ['tipo_gasto'], unique=False)
    op.create_index('idx_gastos_rec_usuario', 'gastos_recurrentes', ['usuario_id'], unique=False)

    # === 4) Ingresos ===
    op.create_table(
        'ingresos',
        sa.Column('usuario_id', sa.UUID(), nullable=False),
        sa.Column('categoria_id', sa.UUID(), nullable=False),
        sa.Column('titulo', sa.String(length=255), nullable=False),
        sa.Column('descripcion', sa.Text(), nullable=True),
        sa.Column('importe', sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column('fecha', sa.Date(), nullable=False),
        sa.Column('metodo_pago', sa.String(length=20), nullable=False),
        sa.Column('tipo_ingreso', sa.String(length=20), nullable=False),
        sa.Column('subcategoria', sa.String(length=100), nullable=True),
        sa.Column('metadata_ia', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column('embedding', pgvector.sqlalchemy.Vector(dim=1536), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['categoria_id'], ['categorias.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )
    op.create_index('idx_ingresos_categoria', 'ingresos', ['categoria_id'], unique=False)
    op.create_index('idx_ingresos_fecha', 'ingresos', ['fecha'], unique=False)
    op.create_index('idx_ingresos_usuario_fecha', 'ingresos', ['usuario_id', 'fecha'], unique=False)

    # === 5) Gastos ===
    op.create_table(
        'gastos',
        sa.Column('usuario_id', sa.UUID(), nullable=False),
        sa.Column('categoria_id', sa.UUID(), nullable=False),
        sa.Column('cuenta_por_pagar_id', sa.UUID(), nullable=True),
        sa.Column('gasto_recurrente_id', sa.UUID(), nullable=True),
        sa.Column('titulo', sa.String(length=255), nullable=False),
        sa.Column('descripcion', sa.Text(), nullable=True),
        sa.Column('importe', sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column('fecha', sa.Date(), nullable=False),
        sa.Column('metodo_pago', sa.String(length=20), nullable=False),
        sa.Column('ubicacion', sa.String(length=255), nullable=True),
        sa.Column('es_recurrente', sa.Boolean(), nullable=False),
        sa.Column('metadata_ia', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column('embedding', pgvector.sqlalchemy.Vector(dim=1536), nullable=True),
        sa.Column('categoria_sugerida_ia', sa.UUID(), nullable=True),
        sa.Column('confianza_categoria', sa.Numeric(precision=3, scale=2), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['categoria_id'], ['categorias.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['categoria_sugerida_ia'], ['categorias.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['gasto_recurrente_id'], ['gastos_recurrentes.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )
    op.create_index('idx_gastos_categoria', 'gastos', ['categoria_id'], unique=False)
    op.create_index('idx_gastos_metodo_pago', 'gastos', ['metodo_pago'], unique=False)
    op.create_index('idx_gastos_recurrente', 'gastos', ['gasto_recurrente_id'], unique=False)
    op.create_index('idx_gastos_usuario_fecha', 'gastos', ['usuario_id', 'fecha'], unique=False)

    # === 6) Recordatorios ===
    op.create_table(
        'recordatorios',
        sa.Column('usuario_id', sa.UUID(), nullable=False),
        sa.Column('cuenta_por_pagar_id', sa.UUID(), nullable=False),
        sa.Column('tipo_notificacion', sa.String(length=20), nullable=False),
        sa.Column('fecha_programada', sa.DateTime(timezone=True), nullable=False),
        sa.Column('enviado', sa.Boolean(), nullable=False),
        sa.Column('fecha_envio', sa.DateTime(timezone=True), nullable=True),
        sa.Column('intento_numero', sa.Integer(), nullable=False),
        sa.Column('error_mensaje', sa.Text(), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )

    # === 7) Cuentas por pagar (AL FINAL) ===
    op.create_table(
        'cuentas_por_pagar',
        sa.Column('usuario_id', sa.UUID(), nullable=False),
        sa.Column('gasto_recurrente_id', sa.UUID(), nullable=True),
        sa.Column('categoria_id', sa.UUID(), nullable=False),
        sa.Column('gasto_id', sa.UUID(), nullable=True),
        sa.Column('nombre', sa.String(length=255), nullable=False),
        sa.Column('descripcion', sa.Text(), nullable=True),
        sa.Column('importe', sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column('importe_pagado', sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column('fecha_vencimiento', sa.Date(), nullable=False),
        sa.Column('fecha_corte', sa.Date(), nullable=True),
        sa.Column('fecha_pago', sa.Date(), nullable=True),
        sa.Column('metodo_pago', sa.String(length=20), nullable=False),
        sa.Column('estado', sa.String(length=20), nullable=False),
        sa.Column('numero_tarjeta_ultimos4', sa.String(length=4), nullable=True),
        sa.Column('banco', sa.String(length=100), nullable=True),
        sa.Column('recordatorio_enviado', sa.Boolean(), nullable=False),
        sa.Column('fecha_recordatorio', sa.Date(), nullable=True),
        sa.Column('notas', sa.Text(), nullable=True),
        sa.Column('metadata_ia', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['categoria_id'], ['categorias.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['gasto_id'], ['gastos.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['gasto_recurrente_id'], ['gastos_recurrentes.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('id')
    )
    op.create_index('idx_cpp_estado', 'cuentas_por_pagar', ['estado'], unique=False)
    op.create_index('idx_cpp_gasto_rec', 'cuentas_por_pagar', ['gasto_recurrente_id'], unique=False)
    op.create_index('idx_cpp_usuario_estado', 'cuentas_por_pagar', ['usuario_id', 'estado'], unique=False)
    op.create_index('idx_cpp_vencimiento', 'cuentas_por_pagar', ['fecha_vencimiento'], unique=False)
    op.create_index(op.f('ix_cuentas_por_pagar_estado'), 'cuentas_por_pagar', ['estado'], unique=False)
    op.create_index(op.f('ix_cuentas_por_pagar_fecha_vencimiento'), 'cuentas_por_pagar', ['fecha_vencimiento'], unique=False)
    op.create_index(op.f('ix_cuentas_por_pagar_usuario_id'), 'cuentas_por_pagar', ['usuario_id'], unique=False)


def downgrade() -> None:
    # drop in reverse order
    op.drop_table('cuentas_por_pagar')
    op.drop_table('recordatorios')
    op.drop_table('gastos')
    op.drop_table('ingresos')
    op.drop_table('gastos_recurrentes')
    op.drop_table('categorias')
    op.drop_table('usuarios')
