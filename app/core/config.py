"""
Configuración de la aplicación CASH IA
Carga variables de entorno y valida configuración
"""
from typing import Any, Dict, List, Optional
from pydantic import AnyHttpUrl, EmailStr, PostgresDsn, RedisDsn, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
import secrets


class Settings(BaseSettings):
    """Configuración principal de la aplicación"""
    
    # ========== Application Settings ==========
    APP_NAME: str = "CASH IA"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False
    API_VERSION: str = "v1"
    TESTING: bool = False
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # ========== Database Settings ==========
    DATABASE_URL: PostgresDsn
    DATABASE_URL_SYNC: Optional[str] = None
    DB_ECHO: bool = False
    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 0
    
    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        """Valida que la URL de la base de datos sea correcta"""
        if not v:
            raise ValueError("DATABASE_URL no puede estar vacía")
        return v
    
    # ========== Redis Settings ==========
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_PASSWORD: Optional[str] = None
    
    # ========== Vector Database Settings ==========
    QDRANT_URL: Optional[str] = "http://localhost:6333"
    QDRANT_API_KEY: Optional[str] = None
    
    # ========== Security Settings ==========
    SECRET_KEY: str = "dev-secret-key-must-be-changed-in-production-via-env"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Password Requirements
    MIN_PASSWORD_LENGTH: int = 8
    REQUIRE_UPPERCASE: bool = True
    REQUIRE_LOWERCASE: bool = True
    REQUIRE_DIGIT: bool = True
    REQUIRE_SPECIAL_CHAR: bool = False
    
    @field_validator("SECRET_KEY", mode="before")
    @classmethod
    def validate_secret_key(cls, v: str) -> str:
        if len(v) < 32:
            raise ValueError("SECRET_KEY debe tener al menos 32 caracteres")
        if cls.model_fields["ENVIRONMENT"].default == "production" and v.startswith("dev-secret-key"):
            raise ValueError("SECRET_KEY por defecto no permitido en producción")
        return v
    
    # ========== AI Services Settings ==========
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    OPENAI_MODEL_MINI: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    OPENAI_MAX_TOKENS: int = 2000
    OPENAI_TEMPERATURE: float = 0.7
    
    # ========== Email Settings ==========
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: Optional[EmailStr] = None
    SMTP_PASSWORD: Optional[str] = None
    SMTP_FROM_EMAIL: EmailStr = "noreply@cashia.com"
    SMTP_FROM_NAME: str = "CASH IA"
    SMTP_USE_TLS: bool = True
    
    # ========== SMS Settings ==========
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_PHONE_NUMBER: Optional[str] = None
    
    # ========== File Upload Settings ==========
    MAX_UPLOAD_SIZE: int = 10485760  # 10MB
    ALLOWED_EXTENSIONS: str = ".xlsx,.xls,.csv,.pdf"
    UPLOAD_DIR: str = "data/uploads"
    
    @property
    def allowed_extensions_list(self) -> List[str]:
        """Retorna lista de extensiones permitidas"""
        return [ext.strip() for ext in self.ALLOWED_EXTENSIONS.split(",")]
    
    # ========== CORS Settings ==========
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: str = "*"
    CORS_ALLOW_HEADERS: str = "*"
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Retorna lista de orígenes permitidos para CORS"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
    
    # ========== Rate Limiting ==========
    RATE_LIMIT_PER_MINUTE: int = 60
    RATE_LIMIT_PER_HOUR: int = 1000
    
    # ========== Celery Settings ==========
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"
    
    # ========== Monitoring & Logging ==========
    LOG_LEVEL: str = "INFO"
    SENTRY_DSN: Optional[str] = None
    ENABLE_METRICS: bool = True
    
    # ========== Feature Flags ==========
    ENABLE_AI_CATEGORIZATION: bool = True
    ENABLE_AI_INSIGHTS: bool = True
    ENABLE_EMAIL_NOTIFICATIONS: bool = True
    ENABLE_SMS_NOTIFICATIONS: bool = False
    ENABLE_PUSH_NOTIFICATIONS: bool = False
    
    # ========== Locale & Timezone ==========
    DEFAULT_TIMEZONE: str = "America/Mexico_City"
    DEFAULT_LOCALE: str = "es_MX"
    DEFAULT_CURRENCY: str = "MXN"
    
    # ========== External APIs ==========
    PLAID_CLIENT_ID: Optional[str] = None
    PLAID_SECRET: Optional[str] = None
    PLAID_ENVIRONMENT: str = "sandbox"
    
    # Configuración de Pydantic Settings
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )
    
    # ========== Computed Properties ==========
    
    @property
    def database_url_sync(self) -> str:
        """Convierte URL async a sync para uso con Alembic"""
        if not self.DATABASE_URL:
            raise ValueError("DATABASE_URL no está configurada.")
        return str(self.DATABASE_URL).replace("postgresql+asyncpg://", "postgresql://")

    
    @property
    def is_development(self) -> bool:
        """Verifica si está en modo desarrollo"""
        return self.ENVIRONMENT == "development"
    
    @property
    def is_production(self) -> bool:
        """Verifica si está en modo producción"""
        return self.ENVIRONMENT == "production"
    
    @property
    def is_testing(self) -> bool:
        """Verifica si está en modo testing"""
        return self.TESTING or self.ENVIRONMENT == "testing"
    
    def get_ai_enabled_features(self) -> Dict[str, bool]:
        """Retorna dict con features de IA habilitadas"""
        return {
            "categorization": self.ENABLE_AI_CATEGORIZATION,
            "insights": self.ENABLE_AI_INSIGHTS,
        }
    
    def validate_configuration(self) -> List[str]:
        """
        Valida la configuración y retorna lista de warnings
        """
        warnings = []
        
        # Validar configuración de IA
        if self.ENABLE_AI_CATEGORIZATION or self.ENABLE_AI_INSIGHTS:
            if not self.OPENAI_API_KEY:
                warnings.append("⚠️  OPENAI_API_KEY no está configurado. Features de IA deshabilitadas.")
        
        # Validar configuración de email
        if self.ENABLE_EMAIL_NOTIFICATIONS:
            if not self.SMTP_USER or not self.SMTP_PASSWORD:
                warnings.append("⚠️  Credenciales SMTP no configuradas. Notificaciones por email deshabilitadas.")
        
        # Validar configuración de SMS
        if self.ENABLE_SMS_NOTIFICATIONS:
            if not all([self.TWILIO_ACCOUNT_SID, self.TWILIO_AUTH_TOKEN, self.TWILIO_PHONE_NUMBER]):
                warnings.append("⚠️  Credenciales Twilio no configuradas. Notificaciones SMS deshabilitadas.")
        
        # Validar SECRET_KEY en producción
        if self.is_production and self.SECRET_KEY == secrets.token_urlsafe(32):
            warnings.append("🚨 CRÍTICO: SECRET_KEY usando valor por defecto en producción!")
        
        return warnings


# Instancia global de configuración
settings = Settings()

# Validar configuración al importar
config_warnings = settings.validate_configuration()
if config_warnings:
    print("\n" + "="*60)
    print("⚙️  ADVERTENCIAS DE CONFIGURACIÓN")
    print("="*60)
    for warning in config_warnings:
        print(warning)
    print("="*60 + "\n")


"""from pathlib import Path
from pydantic_settings import BaseSettings

# Ruta base del proyecto
PROJECT_ROOT = Path(__file__).resolve().parent.parent  # src/

# Rutas de datos
DATA_DIR = PROJECT_ROOT / "data"
PRUEBAS_DIR = DATA_DIR / "pruebas"
EXCEL_FILE_PATH = PRUEBAS_DIR / "transacciones_prueba.xlsx"

class Settings (BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str"""