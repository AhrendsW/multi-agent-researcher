"""Shared test fixtures for the multi-agent research system."""

import pytest

from src.config import Settings


@pytest.fixture(autouse=True)
def set_fake_api_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set fake API keys so CrewAI Agent initialization does not fail."""
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-fake-key-for-testing-only")


@pytest.fixture
def settings() -> Settings:
    """Create test settings with default values."""
    return Settings(
        OPENAI_API_KEY="sk-test-fake-key-for-testing-only",
        TAVILY_API_KEY="test-tavily-key",
        DEFAULT_MODEL="gpt-4o-mini",
        MAX_ITERATIONS=5,
        OUTPUT_DIR="./test_output",
    )
