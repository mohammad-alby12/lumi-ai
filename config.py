
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    app_env: str = "development"
    app_name: str = "LUMI AI API"
    api_prefix: str = "/api/v1"
    cors_origins: str = "http://localhost:3000"
    frontend_url: str = "http://localhost:3000"
    database_url: str = ""
    jwt_secret: str = "CHANGE_ME_CHANGE_ME_CHANGE_ME_32_BYTES"
    jwt_expire_minutes: int = 10080
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    anthropic_model: str = "claude-3-5-haiku-latest"
    ai_primary_provider: str = "openai"
    ai_fallback_provider: str = "anthropic"
    tavily_api_key: str = ""
    guest_daily_limit: int = 20
    user_daily_limit: int = 200
    max_message_chars: int = 20000
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_list(self):
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

@lru_cache
def get_settings():
    return Settings()

settings = get_settings()
