from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "Skill Demand Predictor"
    api_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./skill_demand.db"
    model_backend: str = "sklearn"
    dashboard_port: int = 8501

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
