from unittest.mock import Mock

import httpx
import pytest

from services.auth import AuthService


def test_get_current_user_returns_operator_role():
    api_client = Mock()
    api_client.get.return_value = {"role": "operator"}

    service = AuthService(api_client)

    result = service.get_current_user("operator-test-key")

    assert result == {"role": "operator"}
    api_client.get.assert_called_once_with(
        "/auth/me",
        headers={"Authorization": "Bearer operator-test-key"},
    )


def test_get_current_user_returns_reviewer_role():
    api_client = Mock()
    api_client.get.return_value = {"role": "reviewer"}

    service = AuthService(api_client)

    result = service.get_current_user("reviewer-test-key")

    assert result == {"role": "reviewer"}
    api_client.get.assert_called_once_with(
        "/auth/me",
        headers={"Authorization": "Bearer reviewer-test-key"},
    )


def test_get_current_user_raises_http_error_when_api_key_is_invalid():
    api_key = "invalid-api-key"

    api_client = Mock()
    api_client.get.side_effect = httpx.HTTPStatusError(
        "Unauthorized",
        request=httpx.Request("GET", "https://api.example.test/auth/me"),
        response=httpx.Response(401),
    )

    service = AuthService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.get_current_user(api_key)

    assert exc_info.value.response.status_code == 401

    api_client.get.assert_called_once_with(
        "/auth/me",
        headers={"Authorization": f"Bearer {api_key}"},
    )
