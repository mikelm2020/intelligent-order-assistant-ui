def test_get_current_user_returns_operator_role():
    from unittest.mock import Mock

    from services.auth import AuthService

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
    from unittest.mock import Mock

    from services.auth import AuthService

    api_client = Mock()
    api_client.get.return_value = {"role": "reviewer"}

    service = AuthService(api_client)

    result = service.get_current_user("reviewer-test-key")

    assert result == {"role": "reviewer"}
    api_client.get.assert_called_once_with(
        "/auth/me",
        headers={"Authorization": "Bearer reviewer-test-key"},
    )
