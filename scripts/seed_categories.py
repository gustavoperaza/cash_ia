"""
Script para poblar categorías predeterminadas
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from sqlalchemy import select
from app.core.database import async_session_maker
from app.models.categoria import Categoria


# Categorías predeterminadas
CATEGORIAS_PREDETERMINADAS = [
    # GASTOS
    {"nombre": "Salud", "tipo": "gasto", "icono": "Activity", "color": "#EF4444"},
    {"nombre": "Ejercicio", "tipo": "gasto", "icono": "Dumbbell", "color": "#F97316"},
    {"nombre": "Celular", "tipo": "gasto", "icono": "Smartphone", "color": "#3B82F6"},
    {"nombre": "Automóvil", "tipo": "gasto", "icono": "Car", "color": "#6B7280"},
    {"nombre": "Alimentos", "tipo": "gasto", "icono": "Utensils", "color": "#10B981"},
    {"nombre": "Entretenimiento", "tipo": "gasto", "icono": "Film", "color": "#8B5CF6"},
    {"nombre": "Hogar", "tipo": "gasto", "icono": "Home", "color": "#EAB308"},
    {"nombre": "Educación", "tipo": "gasto", "icono": "GraduationCap", "color": "#6366F1"},
    {"nombre": "Compras", "tipo": "gasto", "icono": "ShoppingBag", "color": "#EC4899"},
    {"nombre": "Transporte", "tipo": "gasto", "icono": "Bus", "color": "#14B8A6"},
    {"nombre": "Servicios", "tipo": "gasto", "icono": "Zap", "color": "#F59E0B"},
    {"nombre": "Ropa", "tipo": "gasto", "icono": "Shirt", "color": "#A855F7"},
    {"nombre": "Mascotas", "tipo": "gasto", "icono": "PawPrint", "color": "#F472B6"},
    {"nombre": "Viajes", "tipo": "gasto", "icono": "Plane", "color": "#06B6D4"},
    {"nombre": "Regalos", "tipo": "gasto", "icono": "Gift", "color": "#FB923C"},
    {"nombre": "Suscripciones", "tipo": "gasto", "icono": "CreditCard", "color": "#8B5CF6"},
    {"nombre": "Otros Gastos", "tipo": "gasto", "icono": "MoreHorizontal", "color": "#94A3B8"},
    
    # INGRESOS
    {"nombre": "Nómina", "tipo": "ingreso", "icono": "Briefcase", "color": "#10B981"},
    {"nombre": "Negocio", "tipo": "ingreso", "icono": "Store", "color": "#3B82F6"},
    {"nombre": "Freelance", "tipo": "ingreso", "icono": "Laptop", "color": "#8B5CF6"},
    {"nombre": "Inversiones", "tipo": "ingreso", "icono": "TrendingUp", "color": "#10B981"},
    {"nombre": "Rentas", "tipo": "ingreso", "icono": "Building", "color": "#F59E0B"},
    {"nombre": "E-commerce", "tipo": "ingreso", "icono": "ShoppingCart", "color": "#EC4899"},
    {"nombre": "Redes Sociales", "tipo": "ingreso", "icono": "Share2", "color": "#6366F1"},
    {"nombre": "Bonos", "tipo": "ingreso", "icono": "Award", "color": "#EAB308"},
    {"nombre": "Otros Ingresos", "tipo": "ingreso", "icono": "Plus", "color": "#14B8A6"},
]


async def seed_categories():
    """Poblar categorías predeterminadas"""
    print("\n" + "="*60)
    print("🌱 POBLANDO CATEGORÍAS PREDETERMINADAS")
    print("="*60)
    
    async with async_session_maker() as session:
        # Verificar si ya existen categorías
        result = await session.execute(
            select(Categoria).where(Categoria.es_predeterminada == True)
        )
        existing_categories = result.scalars().all()
        
        if existing_categories:
            print(f"⚠️  Ya existen {len(existing_categories)} categorías predeterminadas")
            print("¿Deseas eliminarlas y recrearlas? (s/n): ", end="")
            response = input().lower()
            
            if response != 's':
                print("❌ Operación cancelada")
                return
            
            # Eliminar categorías existentes
            for cat in existing_categories:
                await session.delete(cat)
            await session.commit()
            print(f"🗑️  {len(existing_categories)} categorías eliminadas")
        
        # Crear categorías predeterminadas
        categorias_creadas = 0
        
        for cat_data in CATEGORIAS_PREDETERMINADAS:
            categoria = Categoria(
                usuario_id=None,  # NULL para categorías predeterminadas
                nombre=cat_data["nombre"],
                tipo=cat_data["tipo"],
                icono=cat_data["icono"],
                color=cat_data["color"],
                es_predeterminada=True,
                activa=True,
            )
            session.add(categoria)
            categorias_creadas += 1
        
        await session.commit()
        
        print(f"\n✅ {categorias_creadas} categorías creadas exitosamente")
        
        # Mostrar resumen
        result = await session.execute(
            select(Categoria).where(Categoria.es_predeterminada == True)
        )
        all_categories = result.scalars().all()
        
        gastos = [c for c in all_categories if c.tipo == "gasto"]
        ingresos = [c for c in all_categories if c.tipo == "ingreso"]
        
        print(f"\n📊 Resumen:")
        print(f"   • Categorías de GASTOS: {len(gastos)}")
        print(f"   • Categorías de INGRESOS: {len(ingresos)}")
        print(f"   • TOTAL: {len(all_categories)}")
        
        print("\n" + "="*60)
        print("🎉 ¡Categorías pobladas exitosamente!")
        print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(seed_categories())