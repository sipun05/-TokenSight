"""
Configuration management for TokenSight AI
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""
    
    # App settings
    APP_NAME: str = "TokenSight AI"
    ENV: str = "development"
    DEBUG: bool = True
    
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # CORS settings
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # Database settings
    DATABASE_URL: str = "postgresql://user:password@postgres:5432/tokensight"
    DATABASE_ECHO: bool = False
    
    # Redis settings
    REDIS_URL: str = "redis://redis:6379/0"
    
    # OpenAI settings
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"   # default — cheap & fast
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # Vector DB settings
    PGVECTOR_CONNECTION: str = "postgresql://user:password@postgres:5432/tokensight"
    
    # File storage settings
    STORAGE_TYPE: str = "minio"  # "minio" or "s3"
    MINIO_ENDPOINT: str = "minio:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin"
    MINIO_BUCKET: str = "tokensight"
    
    # Celery settings
    CELERY_BROKER_URL: str = "redis://redis:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://redis:6379/2"
    
    # MCP settings
    MCP_SERVERS: dict = {
        "gmail": {"enabled": False, "host": "localhost", "port": 3001},
        "github": {"enabled": False, "host": "localhost", "port": 3002},
        "slack": {"enabled": False, "host": "localhost", "port": 3003},
        "gdrive": {"enabled": False, "host": "localhost", "port": 3004},
    }
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
