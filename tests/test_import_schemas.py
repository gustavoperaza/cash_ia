# tests/test_schemas.py
from app.schemas import UsuarioCreate, IngresoCreate, GastoCreate
from decimal import Decimal
from datetime import date

print("🔎 Iniciando test de schemas...")

# Test 1: Usuario válido
try:
    user = UsuarioCreate(
        nombre="Juan Pérez",
        email="juan@example.com",
        password="Password123",
        tipo_usuario="personal"
    )
    print(f"✅ Usuario válido: {user.nombre}")
except Exception as e:
    print(f"❌ Error en Usuario válido: {e}")

# Test 2: Contraseña débil
try:
    user = UsuarioCreate(
        nombre="Juan",
        email="juan@example.com",
        password="12345678",
        tipo_usuario="personal"
    )
    print("❌ No debería pasar esta validación de contraseña")
except ValueError as e:
    print(f"✅ Validación correcta (contraseña débil): {e}")

# Test 3: Ingreso válido
try:
    ingreso = IngresoCreate(
        categoria_id=1,
        titulo="Salario",
        importe=Decimal("15000.50"),
        fecha=date.today(),
        metodo_pago="transferencia",
        tipo_ingreso="nomina"
    )
    print(f"✅ Ingreso válido: ${ingreso.importe}")
except Exception as e:
    print(f"❌ Error en Ingreso válido: {e}")

# Test 4: Gasto válido
try:
    gasto = GastoCreate(
        categoria_id=1,
        titulo="Supermercado",
        importe=Decimal("1250.75"),
        fecha=date.today(),
        metodo_pago="tc"
    )
    print(f"✅ Gasto válido: ${gasto.importe}")
except Exception as e:
    print(f"❌ Error en Gasto válido: {e}")

print("\n🎉 ¡Todos los tests finalizaron!")
