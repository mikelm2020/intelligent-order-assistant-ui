import httpx
import pytest

from api.client import APIClient


def test_get_returns_json_response():
    expected_data = [
        {"id": 1, "name": "Producto A"},
        {"id": 2, "name": "Producto B"},
    ]

    def handler(request):
        assert request.method == "GET"
        assert request.url.path == "/customers"

        return httpx.Response(
            status_code=200,
            json=expected_data,
        )

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    try:
        result = client.get("/customers")
    finally:
        client.close()

    assert result == expected_data


def test_get_preserves_base_url_path_prefix():
    expected_data = {"id": 1}

    def handler(request):
        assert request.url.path == "/api/v1/customers"

        return httpx.Response(
            status_code=200,
            json=expected_data,
        )

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test/api/v1",
        transport=transport,
    )

    try:
        result = client.get("/customers")
    finally:
        client.close()

    assert result == expected_data


def test_get_sends_headers():
    expected_data = {"role": "operator"}
    expected_authorization = "Bearer test-api-key"

    def handler(request):
        assert request.method == "GET"
        assert request.url.path == "/auth/me"
        assert request.headers["Authorization"] == expected_authorization

        return httpx.Response(
            status_code=200,
            json=expected_data,
        )

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    try:
        result = client.get(
            "/auth/me",
            headers={"Authorization": expected_authorization},
        )
    finally:
        client.close()

    assert result == expected_data


def test_get_raises_http_error_when_resource_not_found():
    def handler(request):
        return httpx.Response(status_code=404)

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    try:
        with pytest.raises(httpx.HTTPStatusError) as exc_info:
            client.get("/customers/999")
    finally:
        client.close()

    assert exc_info.value.response.status_code == 404


def test_get_raises_http_error_when_unauthorized():
    def handler(request):
        return httpx.Response(status_code=401)

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    try:
        with pytest.raises(httpx.HTTPStatusError) as exc_info:
            client.get("/customers")
    finally:
        client.close()

    assert exc_info.value.response.status_code == 401


def test_get_raises_connect_error_when_connection_fails():
    def handler(request):
        raise httpx.ConnectError(
            "Connection failed",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    try:
        with pytest.raises(httpx.ConnectError):
            client.get("/customers")
    finally:
        client.close()


def test_get_raises_timeout_when_request_exceeds_time_limit():
    def handler(request):
        raise httpx.ReadTimeout(
            "Request timed out",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    try:
        with pytest.raises(httpx.TimeoutException):
            client.get("/customers")
    finally:
        client.close()


def test_client_closes_when_exiting_context_manager():
    transport = httpx.MockTransport(
        lambda request: httpx.Response(
            status_code=200,
            json={"message": "OK"},
        )
    )

    with APIClient(
        base_url="https://api.example.test",
        transport=transport,
    ) as client:
        assert client.get("/health") == {"message": "OK"}

    assert client.client.is_closed


def test_client_closes_when_exception_occurs_inside_context_manager():
    transport = httpx.MockTransport(
        lambda request: httpx.Response(
            status_code=200,
            json={"message": "OK"},
        )
    )

    client = APIClient(
        base_url="https://api.example.test",
        transport=transport,
    )

    with pytest.raises(ValueError, match="Unexpected error"), client:
        raise ValueError("Unexpected error")

    assert client.client.is_closed


def test_post_sends_json_and_returns_response():
    request_data = {
        "customer_id": 10,
        "product_id": 25,
        "quantity": 3,
    }

    expected_response = {
        "id": 100,
        "customer_id": 10,
        "product_id": 25,
        "quantity": 3,
    }

    def handler(request):
        assert request.method == "POST"
        assert request.url.path == "/orders"
        assert request.headers["content-type"] == "application/json"

        import json

        assert json.loads(request.content) == request_data

        return httpx.Response(
            status_code=201,
            json=expected_response,
        )

    transport = httpx.MockTransport(handler)

    with APIClient(
        base_url="https://api.example.test",
        transport=transport,
    ) as client:
        result = client.post("/orders", json=request_data)

    assert result == expected_response


def test_post_raises_http_error_when_validation_fails():
    def handler(request):
        return httpx.Response(
            status_code=422,
            json={
                "detail": "Invalid quantity",
            },
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.HTTPStatusError) as exc_info,
    ):
        client.post(
            "/orders",
            json={"quantity": -3},
        )

    assert exc_info.value.response.status_code == 422


def test_post_raises_connect_error_when_connection_fails():
    def handler(request):
        raise httpx.ConnectError(
            "Connection failed",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.ConnectError),
    ):
        client.post(
            "/orders",
            json={"quantity": 3},
        )


def test_post_raises_timeout_when_request_exceeds_time_limit():
    def handler(request):
        raise httpx.ReadTimeout(
            "Request timed out",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.TimeoutException),
    ):
        client.post(
            "/orders",
            json={"quantity": 3},
        )


def test_put_sends_json_and_returns_response():
    request_data = {
        "customer_id": 10,
        "product_id": 25,
        "quantity": 5,
    }

    expected_response = {
        "id": 100,
        "customer_id": 10,
        "product_id": 25,
        "quantity": 5,
    }

    def handler(request):
        assert request.method == "PUT"
        assert request.url.path == "/orders/100"
        assert request.headers["content-type"] == "application/json"

        import json

        assert json.loads(request.content) == request_data

        return httpx.Response(
            status_code=200,
            json=expected_response,
        )

    transport = httpx.MockTransport(handler)

    with APIClient(
        base_url="https://api.example.test",
        transport=transport,
    ) as client:
        result = client.put("/orders/100", json=request_data)

    assert result == expected_response


def test_put_raises_http_error_when_resource_not_found():
    def handler(request):
        return httpx.Response(
            status_code=404,
            json={
                "detail": "Order not found",
            },
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.HTTPStatusError) as exc_info,
    ):
        client.put(
            "/orders/999",
            json={"quantity": 5},
        )

    assert exc_info.value.response.status_code == 404


def test_put_raises_connect_error_when_connection_fails():
    def handler(request):
        raise httpx.ConnectError(
            "Connection failed",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.ConnectError),
    ):
        client.put(
            "/orders/100",
            json={"quantity": 5},
        )


def test_put_raises_timeout_when_request_exceeds_time_limit():
    def handler(request):
        raise httpx.ReadTimeout(
            "Request timed out",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.TimeoutException),
    ):
        client.put(
            "/orders/100",
            json={"quantity": 5},
        )


def test_patch_sends_partial_json_and_returns_response():
    request_data = {"quantity": 8}

    expected_response = {
        "id": 100,
        "customer_id": 10,
        "product_id": 25,
        "quantity": 8,
    }

    def handler(request):
        assert request.method == "PATCH"
        assert request.url.path == "/orders/100"
        assert request.headers["content-type"] == "application/json"
        assert request.read() == b'{"quantity":8}'

        return httpx.Response(
            200,
            json=expected_response,
        )

    transport = httpx.MockTransport(handler)

    with APIClient(
        base_url="https://api.example.test",
        transport=transport,
    ) as client:
        response = client.patch(
            "/orders/100",
            json=request_data,
        )

    assert response == expected_response


def test_patch_raises_http_error_when_resource_not_found():
    def handler(request):
        return httpx.Response(404)

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.HTTPStatusError) as exc_info,
    ):
        client.patch(
            "/orders/100",
            json={"quantity": 8},
        )

    assert exc_info.value.response.status_code == 404


def test_patch_raises_connect_error_when_connection_fails():
    def handler(request):
        raise httpx.ConnectError(
            "Connection failed",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.ConnectError),
    ):
        client.patch(
            "/orders/100",
            json={"quantity": 8},
        )


def test_patch_raises_timeout_when_request_exceeds_time_limit():
    def handler(request):
        raise httpx.ReadTimeout(
            "Request timed out",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.TimeoutException),
    ):
        client.patch(
            "/orders/100",
            json={"quantity": 8},
        )


def test_delete_returns_none_when_response_is_204():
    def handler(request):
        assert request.method == "DELETE"
        assert request.url.path == "/orders/100"

        return httpx.Response(204)

    transport = httpx.MockTransport(handler)

    with APIClient(
        base_url="https://api.example.test",
        transport=transport,
    ) as client:
        response = client.delete("/orders/100")

    assert response is None


def test_delete_returns_json_when_response_is_200():
    def handler(request):
        assert request.method == "DELETE"
        assert request.url.path == "/orders/100"

        return httpx.Response(
            200,
            json={"message": "Order deleted"},
        )

    transport = httpx.MockTransport(handler)

    with APIClient(
        base_url="https://api.example.test",
        transport=transport,
    ) as client:
        response = client.delete("/orders/100")

    assert response == {"message": "Order deleted"}


def test_delete_raises_http_error_when_resource_not_found():
    def handler(request):
        assert request.method == "DELETE"
        assert request.url.path == "/orders/100"

        return httpx.Response(404)

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.HTTPStatusError) as exc_info,
    ):
        client.delete("/orders/100")

    assert exc_info.value.response.status_code == 404


def test_delete_raises_connect_error_when_connection_fails():
    def handler(request):
        raise httpx.ConnectError("Connection failed")

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.ConnectError),
    ):
        client.delete("/orders/100")


def test_delete_raises_timeout_when_request_exceeds_time_limit():
    def handler(request):
        raise httpx.ReadTimeout("Request timed out")

    transport = httpx.MockTransport(handler)

    with (
        APIClient(
            base_url="https://api.example.test",
            transport=transport,
        ) as client,
        pytest.raises(httpx.TimeoutException),
    ):
        client.delete("/orders/100")
