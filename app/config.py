from pydantic import BaseSettings


class Settings(BaseSettings):
    APP_ENV: str = "development"
    HOST: str = "127.0.0.1"
    PORT: int = 8000

    VENDOR_MOCKS: str = "internal"

    CACHE_TTL_SECONDS: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
