"""
CRUD de Cuenta por Pagar
Archivo: app/crud/cuenta_por_pagar.py
"""
from datetime import date
from decimal import Decimal
from typing import List, Optional
from sqlalchemy import select, func, and_, extract
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.cuenta_por_pagar import CuentaPorPagar
from app.schemas.cuenta_por_pagar import CuentaPorPagarCreate, CuentaPorPagarUpdate


class CRUDCuentaPorPagar(CRUDBase[CuentaPorPagar, CuentaPorPagarCreate, CuentaPorPagarUpdate]):
    """CRUD específico para Cuenta por Pagar"""
    
    async def get_pendientes(
        self,
        db: AsyncSession,
        *,
        usuario_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[CuentaPorPagar]:
        """
        Obtener cuentas pendientes de pago
        
        Args:
            db: Sesión de base de datos
            usuario_id: ID del usuario
            skip: Registros a saltar
            limit: Límite de registros
            
        Returns:
            Lista de cuentas pendientes
        """
        result = await db.execute(
            select(CuentaPorPagar).where(
                CuentaPorPagar.usuario_id == usuario_id,
                CuentaPorPagar.pagada == False
            )
            .order_by(CuentaPorPagar.fecha_vencimiento.asc())
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()
    
    async def get_vencidas(
        self,
        db: AsyncSession,
        *,
        usuario_id: int,
        fecha_corte: date
    ) -> List[CuentaPorPagar]:
        """
        Obtener cuentas vencidas a una fecha
        
        Args:
            db: Sesión de base de datos
            usuario_id: ID del usuario
            fecha_corte: Fecha de corte para considerar vencimiento
            
        Returns:
            Lista de cuentas vencidas
        """
        result = await db.execute(
            select(CuentaPorPagar).where(
                CuentaPorPagar.usuario_id == usuario_id,
                CuentaPorPagar.pagada == False,
                CuentaPorPagar.fecha_vencimiento < fecha_corte
            ).order_by(CuentaPorPagar.fecha_vencimiento.asc())
        )
        return result.scalars().all()
    
    async def get_proximas_vencer(
        self,
        db: AsyncSession,
        *,
        usuario_id: int,
        fecha_desde: date,
        fecha_hasta: date
    ) -> List[CuentaPorPagar]:
        """
        Obtener cuentas próximas a vencer en un rango de fechas
        
        Args:
            db: Sesión de base de datos
            usuario_id: ID del usuario
            fecha_desde: Fecha inicial
            fecha_hasta: Fecha final
            
        Returns:
            Lista de cuentas próximas a vencer
        """
        result = await db.execute(
            select(CuentaPorPagar).where(
                CuentaPorPagar.usuario_id == usuario_id,
                CuentaPorPagar.pagada == False,
                CuentaPorPagar.fecha_vencimiento >= fecha_desde,
                CuentaPorPagar.fecha_vencimiento <= fecha_hasta
            ).order_by(CuentaPorPagar.fecha_vencimiento.asc())
        )
        return result.scalars().all()
    
    async def marcar_como_pagada(
        self,
        db: AsyncSession,
        *,
        cuenta_id: int,
        usuario_id: int,
        fecha_pago: date
    ) -> Optional[CuentaPorPagar]:
        """
        Marcar cuenta como pagada
        
        Args:
            db: Sesión de base de datos
            cuenta_id: ID de la cuenta
            usuario_id: ID del usuario
            fecha_pago: Fecha en que se realizó el pago
            
        Returns:
            Cuenta actualizada o None si no existe
        """
        cuenta = await self.get(db, id=cuenta_id)
        if not cuenta or cuenta.usuario_id != usuario_id:
            return None
        
        cuenta.pagada = True
        cuenta.fecha_pago = fecha_pago
        
        db.add(cuenta)
        await db.commit()
        await db.refresh(cuenta)
        return cuenta
    
    async def get_total_pendiente(
        self,
        db: AsyncSession,
        *,
        usuario_id: int
    ) -> Decimal:
        """
        Obtener total de deuda pendiente
        
        Args:
            db: Sesión de base de datos
            usuario_id: ID del usuario
            
        Returns:
            Total de deuda pendiente
        """
        result = await db.execute(
            select(func.sum(CuentaPorPagar.importe)).where(
                CuentaPorPagar.usuario_id == usuario_id,
                CuentaPorPagar.pagada == False
            )
        )
        total = result.scalar()
        return total if total else Decimal('0.00')
    
    async def get_by_mes_vencimiento(
        self,
        db: AsyncSession,
        *,
        usuario_id: int,
        anio: int,
        mes: int
    ) -> List[CuentaPorPagar]:
        """
        Obtener cuentas que vencen en un mes específico
        
        Args:
            db: Sesión de base de datos
            usuario_id: ID del usuario
            anio: Año
            mes: Mes (1-12)
            
        Returns:
            Lista de cuentas que vencen en el mes
        """
        result = await db.execute(
            select(CuentaPorPagar).where(
                CuentaPorPagar.usuario_id == usuario_id,
                extract('year', CuentaPorPagar.fecha_vencimiento) == anio,
                extract('month', CuentaPorPagar.fecha_vencimiento) == mes
            ).order_by(CuentaPorPagar.fecha_vencimiento.asc())
        )
        return result.scalars().all()


# Instancia global del CRUD
cuenta_por_pagar = CRUDCuentaPorPagar(CuentaPorPagar)