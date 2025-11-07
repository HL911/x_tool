from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # 应用配置
    app_name: str = "Twitter Bot API"
    app_version: str = "1.0.0"
    debug: bool = True
    secret_key: str = "your-secret-key-here"
    
    # 数据库配置
    database_url: str = "postgresql://twitter_user:twitter_password@localhost:5432/twitter_bot"
    postgres_db: str = "twitter_bot"
    postgres_user: str = "twitter_user"
    postgres_password: str = "twitter_password"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    
    # Redis配置
    redis_url: str = "redis://localhost:6379/0"
    
    # Twitter API配置
    twitter_bearer_token: Optional[str] = None
    twitter_api_key: Optional[str] = None
    twitter_api_secret: Optional[str] = None
    twitter_access_token: Optional[str] = None
    twitter_access_token_secret: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
