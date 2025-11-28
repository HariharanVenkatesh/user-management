from pydantic import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "UserManagement"
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    DATABASE_URL: str
    UPLOAD_DIR: str = "uploads"
    ALGORITHM: str = "HS256"

    class Config:
        env_file = "../.env"
        env_file_encoding = "utf-8"

settings = Settings()
