from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# This works no matter which folder you run the app from.
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Settings(BaseSettings):
    # Fields with no default are REQUIRED: the app won't start without them.
    DATABASE_URL: str
    SECRET_KEY: str

    # Fields with a default are optional in .env.
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60   # converted from text to a number
    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_MB: int = 10

    # Algorithm used to sign login tokens (HS256 = one shared secret key).
    JWT_ALGORITHM: str = "HS256"

    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


settings = Settings()