import httpx

from utils.session import clear_session, set_authenticated_session


def authenticate_user(auth_service, session_state, api_key: str):
    try:
        user = auth_service.get_current_user(api_key)
    except httpx.HTTPStatusError as error:
        if error.response.status_code == 401 and (
            session_state.get("api_key") or session_state.get("user_role")
        ):
            clear_session(session_state)
        raise

    set_authenticated_session(
        session_state,
        api_key,
        user["role"],
    )


def get_authentication_error_message(error: Exception) -> str:
    if isinstance(error, httpx.HTTPStatusError) and error.response.status_code == 401:
        return "API Key inválida. Verifica tus credenciales."

    if isinstance(error, httpx.ConnectError):
        return "No fue posible conectar con el servidor. Inténtalo más tarde."

    if isinstance(error, httpx.TimeoutException):
        return "La solicitud tardó demasiado en responder. Inténtalo más tarde."

    return "Ocurrió un error al intentar iniciar sesión. Inténtalo más tarde."
