def test_initialize_session_state_sets_default_values():
    from utils.session import initialize_session_state

    session_state = {}

    initialize_session_state(session_state)

    assert session_state == {
        "api_key": None,
        "user_role": None,
    }


def test_initialize_session_state_preserves_existing_values():
    from utils.session import initialize_session_state

    session_state = {
        "api_key": "existing-api-key",
        "user_role": "reviewer",
    }

    initialize_session_state(session_state)

    assert session_state == {
        "api_key": "existing-api-key",
        "user_role": "reviewer",
    }


def test_set_authenticated_session_stores_api_key_and_role():
    from utils.session import set_authenticated_session

    session_state = {}

    set_authenticated_session(
        session_state,
        api_key="operator-test-key",
        user_role="operator",
    )

    assert session_state == {
        "api_key": "operator-test-key",
        "user_role": "operator",
    }


def test_clear_session_removes_authentication_data():
    from utils.session import clear_session

    session_state = {
        "api_key": "operator-test-key",
        "user_role": "operator",
    }

    clear_session(session_state)

    assert session_state == {
        "api_key": None,
        "user_role": None,
    }


def test_is_authenticated_returns_true_when_session_is_valid():
    from utils.session import is_authenticated

    session_state = {
        "api_key": "operator-test-key",
        "user_role": "operator",
    }

    assert is_authenticated(session_state) is True


def test_is_authenticated_returns_false_when_api_key_is_missing():
    from utils.session import is_authenticated

    session_state = {
        "api_key": None,
        "user_role": "operator",
    }

    assert is_authenticated(session_state) is False


def test_is_authenticated_returns_false_when_user_role_is_missing():
    from utils.session import is_authenticated

    session_state = {
        "api_key": "operator-test-key",
        "user_role": None,
    }

    assert is_authenticated(session_state) is False


def test_is_authenticated_returns_false_when_session_state_is_empty():
    from utils.session import is_authenticated

    session_state = {}

    assert is_authenticated(session_state) is False
