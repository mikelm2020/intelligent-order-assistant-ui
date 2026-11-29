from unittest.mock import Mock

import httpx
import pytest

from utils.authentication import authenticate_user, get_authentication_error_message


def test_authenticate_user_stores_api_key_and_role():
    auth_service = Mock()
    auth_service.get_current_user.return_value = {"role": "operator"}
    session_state = {}

    authenticate_user(auth_service, session_state, "valid-api-key")

    assert session_state["api_key"] == "valid-api-key"
    assert session_state["user_role"] == "operator"

    auth_service.get_current_user.assert_called_once_with("valid-api-key")


def test_authenticate_user_does_not_set_session_when_api_key_is_invalid():

    auth_service = Mock()
    auth_service.get_current_user.side_effect = httpx.HTTPStatusError(
        "Unauthorized",
        request=httpx.Request("GET", "http://localhost:8000/api/v1/auth/me"),
        response=httpx.Response(401),
    )
    session_state = {}

    with pytest.raises(httpx.HTTPStatusError):
        authenticate_user(auth_service, session_state, "invalid-api-key")

    assert session_state == {}


def test_authenticate_user_does_not_set_session_when_role_is_missing():
    auth_service = Mock()
    auth_service.get_current_user.return_value = {}
    session_state = {}

    with pytest.raises(KeyError):
        authenticate_user(auth_service, session_state, "valid-api-key")

    assert session_state == {}


def test_returns_invalid_api_key_message_for_401():
    error = httpx.HTTPStatusError(
        "Unauthorized",
        request=httpx.Request(
            "GET",
            "http://localhost:8000/api/v1/auth/me",
        ),
        response=httpx.Response(401),
    )

    message = get_authentication_error_message(error)

    assert message == "API Key inválida. Verifica tus credenciales."


def test_returns_generic_message_for_other_http_errors():
    error = httpx.HTTPStatusError(
        "Internal Server Error",
        request=httpx.Request(
            "GET",
            "http://localhost:8000/api/v1/auth/me",
        ),
        response=httpx.Response(500),
    )

    message = get_authentication_error_message(error)

    assert message == (
        "Ocurrió un error al intentar iniciar sesión. Inténtalo más tarde."
    )


def test_returns_connection_error_message_for_connection_errors():
    error = httpx.ConnectError(
        "Connection refused",
        request=httpx.Request(
            "GET",
            "http://localhost:8000/api/v1/auth/me",
        ),
    )

    message = get_authentication_error_message(error)

    assert message == ("No fue posible conectar con el servidor. Inténtalo más tarde.")


def test_returns_timeout_message_for_timeout_errors():
    error = httpx.ReadTimeout(
        "Request timed out",
        request=httpx.Request(
            "GET",
            "http://localhost:8000/api/v1/auth/me",
        ),
    )

    message = get_authentication_error_message(error)

    assert message == (
        "La solicitud tardó demasiado en responder. Inténtalo más tarde."
    )


def test_authenticate_user_clears_previous_session_when_api_key_is_invalid():
    auth_service = Mock()
    auth_service.get_current_user.side_effect = httpx.HTTPStatusError(
        "Unauthorized",
        request=httpx.Request("GET", "http://localhost:8000/api/v1/auth/me"),
        response=httpx.Response(401),
    )
    session_state = {
        "api_key": "previous-valid-key",
        "user_role": "operator",
    }

    with pytest.raises(httpx.HTTPStatusError):
        authenticate_user(auth_service, session_state, "invalid-api-key")

    assert session_state["api_key"] is None
    assert session_state["user_role"] is None
