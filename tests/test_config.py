"""Settings come from environment variables, with safe local defaults."""
import pytest

from regqa.config import Settings


def test_defaults_use_local_ollama() -> None:
    s = Settings(_env_file=None)
    assert s.llm_provider == "ollama"
    assert s.ollama_base_url == "http://localhost:11434"


def test_env_var_overrides_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("REGQA_LLM_PROVIDER", "anthropic")
    assert Settings(_env_file=None).llm_provider == "anthropic"


def test_invalid_provider_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("REGQA_LLM_PROVIDER", "nonsense")
    with pytest.raises(ValueError):
        Settings(_env_file=None)


def test_api_key_is_not_shown_in_repr(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("REGQA_ANTHROPIC_API_KEY", "sk-secret")
    assert "sk-secret" not in repr(Settings(_env_file=None))
