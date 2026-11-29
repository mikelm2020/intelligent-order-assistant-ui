from unittest.mock import patch

import httpx
from streamlit.testing.v1 import AppTest


def test_login_page_displays_title():
    app = AppTest.from_file("../pages/login.py").run()

    assert app.title[0].value == "Iniciar sesión"


def test_login_page_displays_api_key_input():
    app = AppTest.from_file("../pages/login.py").run()

    assert len(app.text_input) == 1
    assert app.text_input[0].label == "API Key"


def test_login_page_api_key_input_is_password_type():
    app = AppTest.from_file("../pages/login.py").run()

    assert app.text_input[0].proto.type == 1


def test_login_page_displays_login_button():
    app = AppTest.from_file("../pages/login.py").run()

    assert len(app.button) == 1
    assert app.button[0].label == "Iniciar sesión"


def test_login_page_displays_warning_when_api_key_is_empty():
    app = AppTest.from_file("../pages/login.py").run()

    app.button[0].click().run()

    assert len(app.warning) == 1
    assert app.warning[0].value == "Por favor, introduce tu API Key."


def test_login_page_displays_warning_when_api_key_contains_only_whitespace():
    app = AppTest.from_file("../pages/login.py").run()

    app.text_input[0].set_value("   ")
    app.button[0].click().run()

    assert len(app.warning) == 1
    assert app.warning[0].value == "Por favor, introduce tu API Key."


def test_login_page_does_not_raise_exception_on_initial_load():
    app = AppTest.from_file("../pages/login.py").run()

    assert len(app.exception) == 0


def test_login_page_stores_authenticated_session():
    app = AppTest.from_file("../pages/login.py").run()

    api_key = "operator-test-key"

    app.text_input[0].set_value(api_key)

    with patch(
        "services.auth.AuthService.get_current_user",
        return_value={"role": "operator"},
    ) as mock_auth:
        app.button[0].click().run()

    mock_auth.assert_called_once()

    assert app.session_state["api_key"] == api_key
    assert app.session_state["user_role"] == "operator"


def test_login_page_displays_error_when_api_key_is_invalid():
    app = AppTest.from_file("../pages/login.py").run()

    app.text_input[0].set_value("invalid-api-key")

    response = httpx.Response(
        status_code=401,
        request=httpx.Request("GET", "/auth/me"),
    )

    with patch(
        "services.auth.AuthService.get_current_user",
        side_effect=httpx.HTTPStatusError(
            "Unauthorized",
            request=response.request,
            response=response,
        ),
    ):
        app.button[0].click().run()

    assert len(app.error) == 1
    assert "API Key inválida" in app.error[0].value


def test_login_page_displays_error_when_backend_is_unavailable():
    app = AppTest.from_file("../pages/login.py").run()

    app.text_input[0].set_value("valid-looking-api-key")

    with patch(
        "services.auth.AuthService.get_current_user",
        side_effect=httpx.ConnectError("Connection refused"),
    ):
        app.button[0].click().run()

    assert len(app.error) == 1
    assert "No fue posible conectar con el servidor" in app.error[0].value


def test_login_page_displays_generic_error_when_server_error_occurs():
    app = AppTest.from_file("../pages/login.py").run()

    app.text_input[0].set_value("valid-looking-api-key")

    response = httpx.Response(
        status_code=500,
        request=httpx.Request("GET", "/auth/me"),
    )

    with patch(
        "services.auth.AuthService.get_current_user",
        side_effect=httpx.HTTPStatusError(
            "Internal Server Error",
            request=response.request,
            response=response,
        ),
    ):
        app.button[0].click().run()

    assert len(app.error) == 1
    assert "Ocurrió un error al intentar iniciar sesión" in app.error[0].value


def test_login_page_clears_previous_session_when_api_key_is_invalid():
    app = AppTest.from_file("../pages/login.py").run()

    # Simulamos que existe una sesión autenticada.
    app.session_state["api_key"] = "previous-valid-key"
    app.session_state["user_role"] = "operator"

    # El usuario intenta autenticarse con otra API Key.
    app.text_input[0].set_value("invalid-api-key")

    response = httpx.Response(
        status_code=401,
        request=httpx.Request("GET", "/auth/me"),
    )

    with patch(
        "services.auth.AuthService.get_current_user",
        side_effect=httpx.HTTPStatusError(
            "Unauthorized",
            request=response.request,
            response=response,
        ),
    ):
        app.button[0].click().run()

    assert app.session_state["api_key"] is None
    assert app.session_state["user_role"] is None


def test_login_page_displays_error_when_request_times_out():
    app = AppTest.from_file("../pages/login.py").run()

    app.text_input[0].set_value("valid-api-key")

    with patch(
        "services.auth.AuthService.get_current_user",
        side_effect=httpx.ReadTimeout("Request timed out"),
    ):
        app.button[0].click().run()

    assert any(
        "La solicitud tardó demasiado en responder" in error.value
        for error in app.error
    )
