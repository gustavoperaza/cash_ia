# main.py
"""
CASH IA - Aplicación Principal FastAPI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import startup_db_check, close_db


# ========== Lifespan Events ==========
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Eventos de inicio y cierre de la aplicación
    """
    # STARTUP
    print("\n🚀 Iniciando CASH IA...")
    
    # Verificar conexión a base de datos
    await startup_db_check()
    
    yield
    
    # SHUTDOWN
    print("\n👋 Cerrando CASH IA...")
    await close_db()


# ========== App Creation ==========
app = FastAPI(
    title=settings.APP_NAME,
    description="Plataforma de gestión financiera personal con IA",
    version="1.0.0",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
    lifespan=lifespan,
)


# ========== Middleware ==========

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ========== Routes ==========

@app.get("/")
async def root():
    """Endpoint raíz - Health check"""
    return {
        "app": settings.APP_NAME,
        "version": "1.0.0",
        "status": "online",
        "environment": settings.ENVIRONMENT,
        "docs": "/docs" if settings.DEBUG else "disabled",
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    from app.core.database import check_db_connection
    
    db_connected = await check_db_connection()
    
    return {
        "status": "healthy" if db_connected else "unhealthy",
        "database": "connected" if db_connected else "disconnected",
        "environment": settings.ENVIRONMENT,
    }


@app.get("/config")
async def config_info():
    """Información de configuración (solo en desarrollo)"""
    if not settings.DEBUG:
        return {"error": "Endpoint solo disponible en modo desarrollo"}
    
    return {
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "debug": settings.DEBUG,
        "database_configured": bool(settings.DATABASE_URL),
        "redis_configured": bool(settings.REDIS_URL),
        "openai_configured": bool(settings.OPENAI_API_KEY),
        "features": settings.get_ai_enabled_features(),
    }


# ========== API Router (próximamente) ==========
# from app.api.router import api_router
# app.include_router(api_router, prefix="/api/v1")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )


"""from fastapi import FastAPI
from src.api.analytics import router as analytics_router   # ajusta el import según dónde guardaste analytics.py

app = FastAPI(
    title="API Financiera PyME",
    description="API para exponer métricas y análisis de transacciones",
    version="1.0.0"
)

# Aquí registras el router de analytics
app.include_router(analytics_router)

# Puedes agregar más routers si tienes más módulos
# from routers import transacciones, usuarios
# app.include_router(transacciones.router)
# app.include_router(usuarios.router)

# Si quieres definir un endpoint raíz de prueba
@app.get("/")
def root():
    return {"message": "API Financiera PyME funcionando correctamente"}"""

