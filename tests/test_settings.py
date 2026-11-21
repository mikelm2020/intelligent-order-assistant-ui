import importlib

import pytest

from config import settings


def test_api_timeout_uses_environment_variable(monkeypatch):
    monkeypatch.setenv("API_TIMEOUT", "60")

    importlib.reload(settings)

    assert settings.API_TIMEOUT == 60.0


def test_api_timeout_uses_default_value(monkeypatch):
    monkeypatch.delenv("API_TIMEOUT", raising=False)

    monkeypatch.setattr(
        "dotenv.load_dotenv",
        lambda *args, **kwargs: None,
    )

    importlib.reload(settings)

    assert settings.API_TIMEOUT == 30.0


def test_api_timeout_raises_value_error_for_invalid_value(monkeypatch):
    monkeypatch.setenv("API_TIMEOUT", "abc")

    with pytest.raises(ValueError):
        importlib.reload(settings)


def test_api_base_url_uses_default_value(monkeypatch):
    monkeypatch.delenv("API_BASE_URL", raising=False)

    monkeypatch.setattr(
        "dotenv.load_dotenv",
        lambda *args, **kwargs: None,
    )

    importlib.reload(settings)

    assert settings.API_BASE_URL == "http://localhost:8000/api/v1"
