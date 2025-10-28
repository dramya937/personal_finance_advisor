
import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./data/app.db")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")

settings = Settings()
