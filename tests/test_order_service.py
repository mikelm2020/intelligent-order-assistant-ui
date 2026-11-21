from unittest.mock import Mock

import httpx
import pytest

from services.order import OrderService


def test_list_orders_returns_order_list():
    orders = [
        {"id": 1, "status": "pending"},
        {"id": 2, "status": "confirmed"},
    ]

    api_client = Mock()
    api_client.get.return_value = orders

    service = OrderService(api_client)

    result = service.list_orders()

    api_client.get.assert_called_once_with("/orders")

    assert result == orders


def test_list_orders_returns_empty_list():
    api_client = Mock()
    api_client.get.return_value = []

    service = OrderService(api_client)

    result = service.list_orders()

    api_client.get.assert_called_once_with("/orders")

    assert result == []


def test_get_order_returns_order():
    order_id = 15

    order = {
        "id": order_id,
        "status": "pending",
        "total": 3500.00,
    }

    api_client = Mock()
    api_client.get.return_value = order

    service = OrderService(api_client)

    result = service.get_order(order_id)

    api_client.get.assert_called_once_with(
        f"/orders/{order_id}",
    )

    assert result == order


def test_get_order_raises_http_error_when_not_found():
    order_id = 999

    api_client = Mock()
    api_client.get.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "GET",
            "https://api.example.test/orders/999",
        ),
        response=httpx.Response(404),
    )

    service = OrderService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.get_order(order_id)

    assert exc_info.value.response.status_code == 404

    api_client.get.assert_called_once_with("/orders/999")


def test_create_order_returns_created_order():
    data = {
        "customer_id": 1,
        "items": [
            {
                "product_id": 10,
                "quantity": 2,
            }
        ],
    }

    created_order = {
        "id": 25,
        "customer_id": 1,
        "status": "pending",
        "total": 7000.00,
    }

    api_client = Mock()
    api_client.post.return_value = created_order

    service = OrderService(api_client)

    result = service.create_order(data)

    api_client.post.assert_called_once_with(
        "/orders",
        json=data,
    )

    assert result == created_order


def test_create_order_raises_http_error_on_conflict():
    data = {
        "customer_id": 1,
        "items": [
            {
                "product_id": 10,
                "quantity": 2,
            }
        ],
    }

    api_client = Mock()
    api_client.post.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "POST",
            "https://api.example.test/orders",
        ),
        response=httpx.Response(409),
    )

    service = OrderService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.create_order(data)

    assert exc_info.value.response.status_code == 409

    api_client.post.assert_called_once_with(
        "/orders",
        json=data,
    )


def test_cancel_order_returns_cancelled_order():
    order_id = 25

    cancelled_order = {
        "id": order_id,
        "status": "cancelled",
        "total": 7000.00,
    }

    api_client = Mock()
    api_client.post.return_value = cancelled_order

    service = OrderService(api_client)

    result = service.cancel_order(order_id)

    api_client.post.assert_called_once_with(
        f"/orders/{order_id}/cancel",
    )

    assert result == cancelled_order


def test_cancel_order_raises_http_error_when_not_found():
    order_id = 999

    api_client = Mock()
    api_client.post.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "POST",
            f"https://api.example.test/orders/{order_id}/cancel",
        ),
        response=httpx.Response(404),
    )

    service = OrderService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.cancel_order(order_id)

    assert exc_info.value.response.status_code == 404

    api_client.post.assert_called_once_with(
        f"/orders/{order_id}/cancel",
    )


def test_confirm_order_returns_confirmed_order():
    order_id = 25

    confirmed_order = {
        "id": order_id,
        "status": "confirmed",
        "total": 7000.00,
    }

    api_client = Mock()
    api_client.post.return_value = confirmed_order

    service = OrderService(api_client)

    result = service.confirm_order(order_id)

    api_client.post.assert_called_once_with(
        f"/orders/{order_id}/confirm",
    )

    assert result == confirmed_order


def test_confirm_order_raises_http_error_when_not_found():
    order_id = 999

    api_client = Mock()
    api_client.post.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "POST",
            f"https://api.example.test/orders/{order_id}/confirm",
        ),
        response=httpx.Response(404),
    )

    service = OrderService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.confirm_order(order_id)

    assert exc_info.value.response.status_code == 404

    api_client.post.assert_called_once_with(
        f"/orders/{order_id}/confirm",
    )
