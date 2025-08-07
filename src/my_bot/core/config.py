from pydantic import BaseSettings

class Settings(BaseSettings):
    BOT_TOKEN: str
    DATABASE_URL: str = "sqlite:///./bot.db"
    REDIS_URL: str | None = None
    ENV: str = "production"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
