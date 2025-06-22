"""Configuration settings for the multi-agent research system."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    OPENAI_API_KEY: str = ""
    OPENAI_BASE_URL: str | None = None
    TAVILY_API_KEY: str = ""
    DEFAULT_MODEL: str = "gpt-4o-mini"
    MAX_ITERATIONS: int = 10
    OUTPUT_DIR: str = "./output"

    model_config = {"env_prefix": "", "env_file": ".env", "env_file_encoding": "utf-8"}


def get_settings() -> Settings:
    """Create and return application settings."""
    return Settings()
