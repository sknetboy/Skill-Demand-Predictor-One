from urllib.parse import quote_plus
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "Skill Demand Predictor"
    api_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./skill_demand.db"
    database_name: str | None = None
    database_user: str | None = None
    database_password: str | None = None
    database_host: str | None = None
    database_port: str | None = None

    @property
    def effective_database_url(self) -> str:
        if self.database_user and self.database_password and self.database_host and self.database_name:
            # Construir URL para PostgreSQL si los campos están presentes usando psycopg (v3)
            # Escapar el password por si contiene caracteres especiales como '@'
            password = quote_plus(self.database_password)
            port = f":{self.database_port}" if self.database_port else ""
            return f"postgresql+psycopg://{self.database_user}:{password}@{self.database_host}{port}/{self.database_name}"
        return self.database_url
    model_backend: str = "sklearn"
    dashboard_port: int = 8501

    # Seguridad
    secret_key: str = "super-secret-key-change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    admin_username: str = "admin"
    admin_password_hash: str = "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6L6s57g7ymQE0uS" # 'admin' por defecto

    # Redis Cache
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    cache_ttl_seconds: int = 3600 # 1 hora

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
