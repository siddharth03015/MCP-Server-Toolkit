from __future__ import annotations

import pytest

from mcp_server_toolkit.config import Settings


def test_openapi_allowed_hosts_from_csv_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MCP_TOOLKIT_OPENAPI_ALLOWED_HOSTS", "httpbin.org, api.example.com")
    settings = Settings(_env_file=None)
    assert settings.openapi_allowed_hosts == ["httpbin.org", "api.example.com"]


def test_openapi_allowed_hosts_from_empty_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MCP_TOOLKIT_OPENAPI_ALLOWED_HOSTS", "")
    settings = Settings(_env_file=None)
    assert settings.openapi_allowed_hosts == []
