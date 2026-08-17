from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central place for every environment-driven value the app needs.

    Reads from a `.env` file locally; in production these come from real
    environment variables instead (no .env file needed there).
    """

    database_url: str
    environment: str = "development"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
