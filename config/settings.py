"""Environment settings"""

from anyio.functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class EnvironmentSettings(BaseSettings):
    """Environment settings for all agents"""

    google_api_key: str
    llm_model: str = "gemini-3.5-flash"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache(maxsize=1)
def get_settings() -> EnvironmentSettings:
    """Return cached application settings singleton"""

    return EnvironmentSettings()
