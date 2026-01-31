from app import schemas

def test_import_all_schemas():
    """
    Verificar que todos los schemas definidos en __all__ de app.schemas
    puedan ser importados correctamente.
    """
    for name in schemas.__all__:
        try:
            obj = getattr(schemas, name)
            print(f"✅ Importado correctamente: {name}")
        except Exception as e:
            print(f"❌ Error importando {name}: {e}")
            raise e  # Detener si uno falla

if __name__ == "__main__":
    print("🔎 Iniciando test de importación de todos los schemas...\n")
    test_import_all_schemas()
    print("\n🎉 Todos los schemas fueron importados exitosamente")
