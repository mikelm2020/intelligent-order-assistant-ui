def initialize_session_state(session_state):
    session_state.setdefault("api_key", None)
    session_state.setdefault("user_role", None)


def set_authenticated_session(session_state, api_key: str, user_role: str):
    session_state["api_key"] = api_key
    session_state["user_role"] = user_role


def clear_session(session_state):
    session_state["api_key"] = None
    session_state["user_role"] = None


def is_authenticated(session_state):
    return bool(session_state.get("api_key") and session_state.get("user_role"))
