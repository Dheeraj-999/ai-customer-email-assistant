from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Google Gemini API key
    google_api_key: str

    # Gemini model name
    google_model: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


# Create a reusable settings object
settings = Settings()