"""Application settings, read from environment variables or a local .env file."""
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration.

    Every value can be overridden with a ``REGQA_`` prefixed environment variable.
    Secrets use ``SecretStr`` so they never leak into logs or ``repr`` output.
    """

    model_config = SettingsConfigDict(env_prefix="REGQA_", env_file=".env", extra="ignore")

    llm_provider: Literal["ollama", "anthropic"] = "ollama"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"
    embedding_model: str = "nomic-embed-text"
    anthropic_api_key: SecretStr | None = None
    anthropic_model: str = "claude-haiku-5-5"
