from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    
    APP_NAME: str = "APP"

    CORS_ALLOW_ORIGINS: list[str] = [
            "http://localhost:8080"
    ]

    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list[str] = ["*"]
    CORS_ALLOW_HEADERS: list[str] = ["*"]

    DATABASE_URL: str

    POOL_PRE_PING : bool = True
    POOL_SIZE : int = 5
    MAX_OVERFLOW : int = 10

    AUTOFLUSH : bool = False
    AUTOCOMMIT : bool = False
    EXPIRE_ON_COMMIT : bool = True

    model_config : SettingsConfigDict = SettingsConfigDict(
            env_file=".env",
    )

settings = Settings()
