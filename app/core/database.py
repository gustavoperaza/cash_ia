"""
Configuración de base de datos con SQLAlchemy Async
"""
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
    AsyncEngine
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.pool import NullPool, QueuePool
from sqlalchemy import event, text

from app.core.config import settings


# ========== Base Declarativa ==========
Base = declarative_base()


# ========== Engine Configuration ==========
def get_engine() -> AsyncEngine:
    """
    Crea y configura el motor de base de datos asíncrono
    """
    engine_kwargs = {
        "url": str(settings.DATABASE_URL),
        "echo": settings.DB_ECHO,
        "pool_pre_ping": True,  # Verifica conexión antes de usar
    }
    
    # Configuración según entorno
    if settings.is_testing:
        # En testing, usamos NullPool para evitar problemas con transacciones
        engine_kwargs["poolclass"] = NullPool
    else:
        # En desarrollo/producción, usamos QueuePool
        #engine_kwargs["poolclass"] = QueuePool
        engine_kwargs["pool_size"] = settings.DB_POOL_SIZE
        engine_kwargs["max_overflow"] = settings.DB_MAX_OVERFLOW
        engine_kwargs["pool_timeout"] = 30
        engine_kwargs["pool_recycle"] = 3600  # Reciclar conexiones cada hora
    
    return create_async_engine(**engine_kwargs)


# Motor principal
engine: AsyncEngine = get_engine()


# ========== Session Factory ==========
async_session_maker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


# ========== Dependency para FastAPI ==========
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency para obtener sesión de base de datos
    
    Uso:
        @app.get("/users")
        async def get_users(db: AsyncSession = Depends(get_db)):
            ...
    """
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


# ========== Database Utilities ==========
async def init_db() -> None:
    """
    Inicializa la base de datos
    Crea todas las tablas si no existen
    """
    async with engine.begin() as conn:
        # Habilitar extensiones de PostgreSQL
        await conn.execute(text('CREATE EXTENSION IF NOT EXISTS "uuid-ossp"'))
        await conn.execute(text('CREATE EXTENSION IF NOT EXISTS "pgcrypto"'))
        await conn.execute(text('CREATE EXTENSION IF NOT EXISTS vector'))
        
        # Crear todas las tablas
        await conn.run_sync(Base.metadata.create_all)
    
    print("✅ Base de datos inicializada correctamente")


async def drop_db() -> None:
    """
    Elimina todas las tablas (CUIDADO: solo para testing)
    """
    if not settings.is_testing:
        raise RuntimeError("drop_db() solo puede ejecutarse en modo testing")
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    
    print("🗑️  Todas las tablas eliminadas")


async def check_db_connection() -> bool:
    """
    Verifica la conexión a la base de datos
    
    Returns:
        bool: True si la conexión es exitosa
    """
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        return True
    except Exception as e:
        print(f"❌ Error de conexión a la base de datos: {e}")
        return False


async def get_db_version() -> str:
    """
    Obtiene la versión de PostgreSQL
    
    Returns:
        str: Versión de PostgreSQL
    """
    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT version()"))
            version = result.scalar()
            return version
    except Exception as e:
        return f"Error obteniendo versión: {e}"


async def close_db() -> None:
    """
    Cierra todas las conexiones de la base de datos
    """
    await engine.dispose()
    print("🔌 Conexiones de base de datos cerradas")


# ========== Event Listeners ==========
@event.listens_for(engine.sync_engine, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    """
    Configura pragmas para SQLite (si se usa en testing)
    """
    if "sqlite" in str(settings.DATABASE_URL):
        cursor = dbapi_conn.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()


# ========== Context Manager para Transacciones ==========
class DatabaseTransaction:
    """
    Context manager para manejar transacciones manualmente
    
    Uso:
        async with DatabaseTransaction() as session:
            user = await session.execute(select(User))
            # Si hay error, automáticamente hace rollback
    """
    def __init__(self):
        self.session: AsyncSession = None
    
    async def __aenter__(self) -> AsyncSession:
        self.session = async_session_maker()
        return self.session
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            await self.session.rollback()
        else:
            await self.session.commit()
        await self.session.close()


# ========== Helper Functions ==========
async def execute_raw_query(query: str, params: dict = None) -> any:
    """
    Ejecuta una query SQL raw de forma segura
    
    Args:
        query: Query SQL con placeholders
        params: Parámetros para la query
    
    Returns:
        Resultado de la query
    """
    async with async_session_maker() as session:
        result = await session.execute(text(query), params or {})
        await session.commit()
        return result


# ========== Database Info ==========
def get_database_info() -> dict:
    """Return safe database config info."""
    url = str(settings.DATABASE_URL)
    # ocultamos la contraseña con ***
    if "@" in url:
        url = url.replace(url.split("@")[0].split(":")[-1], "***")
    return {
        "url": url,
        "echo": settings.DB_ECHO,
        "pool_size": settings.DB_POOL_SIZE if not settings.is_testing else "NullPool",
        "environment": settings.ENVIRONMENT,
    }
# ========== Startup Check ==========
async def startup_db_check() -> None:
    """
    Verificación de base de datos al iniciar la aplicación
    """
    print("\n" + "="*60)
    print("🗄️  VERIFICACIÓN DE BASE DE DATOS")
    print("="*60)
    
    # Info de configuración
    db_info = get_database_info()
    print(f"📊 URL: {db_info['url']}")
    print(f"🔧 Pool Size: {db_info['pool_size']}")
    print(f"🌍 Environment: {db_info['environment']}")
    
    # Verificar conexión
    print("\n🔍 Verificando conexión...")
    is_connected = await check_db_connection()
    
    if is_connected:
        print("✅ Conexión exitosa")
        version = await get_db_version()
        print(f"📌 Versión: {version.split(',')[0]}")
    else:
        print("❌ No se pudo conectar a la base de datos")
        print("💡 Verifica que PostgreSQL esté corriendo")
        print("💡 Comando: docker-compose up -d postgres")
    
    print("="*60 + "\n")