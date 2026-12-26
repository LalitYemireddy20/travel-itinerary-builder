from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    groq_api_key: str = ""
    aviationstack_api_key: str = ""
    tavily_api_key: str = ""
    openweather_api_key: str = ""
    database_url: str = ""


settings = Settings()