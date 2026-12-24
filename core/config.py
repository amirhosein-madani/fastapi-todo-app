from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SECRET_KEY: str
    DEBUG: bool = False

    ALLOWED_HOSTS: list[str] = []

    DATABASE_URL: str

    JWT_ACCESS_TOKEN_EXPIRATION_MINUTES: int = 5
    JWT_REFRESH_TOKEN_EXPIRATION_DAYS: int = 15
    ALGORITHM: str = "HS256"

    AUTH_COOKIE_SECURE: bool = True
    AUTH_COOKIE_SAMESITE: str = "lax"
    AUTH_COOKIE_HTTPONLY: bool = True

    model_config = SettingsConfigDict(
        env_file="envs/dev/.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
