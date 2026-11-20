from unittest.mock import Mock

import httpx
import pytest

from services.customer import CustomerService


def test_list_customers_returns_customer_list():
    customers = [
        {"id": 1, "name": "Customer 1"},
        {"id": 2, "name": "Customer 2"},
    ]

    api_client = Mock()
    api_client.get.return_value = customers

    service = CustomerService(api_client)

    result = service.list_customers()

    api_client.get.assert_called_once_with("/customers")
    assert result == customers


def test_list_customers_returns_empty_list():
    api_client = Mock()
    api_client.get.return_value = []

    service = CustomerService(api_client)

    result = service.list_customers()

    assert result == []


def test_get_customer_returns_customer():
    customer = {
        "id": 15,
        "name": "Customer 15",
    }

    api_client = Mock()
    api_client.get.return_value = customer

    service = CustomerService(api_client)

    result = service.get_customer(15)

    api_client.get.assert_called_once_with("/customers/15")
    assert result == customer


def test_get_customer_raises_http_error_when_not_found():
    api_client = Mock()
    api_client.get.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request("GET", "https://api.example.test/customers/999"),
        response=httpx.Response(404),
    )

    service = CustomerService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.get_customer(999)

    assert exc_info.value.response.status_code == 404
    api_client.get.assert_called_once_with("/customers/999")


def test_create_customer_returns_created_customer():
    customer_data = {
        "name": "New Customer",
        "email": "customer@example.com",
    }

    created_customer = {
        "id": 25,
        **customer_data,
    }

    api_client = Mock()
    api_client.post.return_value = created_customer

    service = CustomerService(api_client)

    result = service.create_customer(customer_data)

    api_client.post.assert_called_once_with(
        "/customers",
        json=customer_data,
    )
    assert result == created_customer


def test_create_customer_raises_http_error_on_conflict():
    customer_data = {
        "name": "Existing Customer",
        "email": "existing@example.com",
    }

    api_client = Mock()
    api_client.post.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "POST",
            "https://api.example.test/customers",
        ),
        response=httpx.Response(409),
    )

    service = CustomerService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.create_customer(customer_data)

    assert exc_info.value.response.status_code == 409

    api_client.post.assert_called_once_with(
        "/customers",
        json=customer_data,
    )


def test_update_customer_returns_updated_customer():
    customer_id = 15

    customer_data = {
        "name": "Updated Customer",
        "email": "updated@example.com",
    }

    updated_customer = {
        "id": customer_id,
        **customer_data,
    }

    api_client = Mock()
    api_client.patch.return_value = updated_customer

    service = CustomerService(api_client)

    result = service.update_customer(customer_id, customer_data)

    api_client.patch.assert_called_once_with(
        f"/customers/{customer_id}",
        json=customer_data,
    )

    assert result == updated_customer


def test_update_customer_raises_http_error_when_not_found():
    customer_id = 999

    customer_data = {
        "name": "Updated Customer",
        "email": "updated@example.com",
    }

    api_client = Mock()
    api_client.patch.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "PATCH",
            "https://api.example.test/customers/999",
        ),
        response=httpx.Response(404),
    )

    service = CustomerService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.update_customer(customer_id, customer_data)

    assert exc_info.value.response.status_code == 404

    api_client.patch.assert_called_once_with(
        "/customers/999",
        json=customer_data,
    )


def test_update_customer_raises_http_error_on_conflict():
    customer_id = 15

    customer_data = {
        "name": "Updated Customer",
        "email": "existing@example.com",
    }

    api_client = Mock()
    api_client.patch.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "PATCH",
            "https://api.example.test/customers/15",
        ),
        response=httpx.Response(409),
    )

    service = CustomerService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.update_customer(customer_id, customer_data)

    assert exc_info.value.response.status_code == 409

    api_client.patch.assert_called_once_with(
        "/customers/15",
        json=customer_data,
    )


def test_delete_customer_returns_none():
    customer_id = 15

    api_client = Mock()
    api_client.delete.return_value = None

    service = CustomerService(api_client)

    result = service.delete_customer(customer_id)

    api_client.delete.assert_called_once_with(
        f"/customers/{customer_id}",
    )

    assert result is None


def test_delete_customer_raises_http_error_when_not_found():
    customer_id = 999

    api_client = Mock()
    api_client.delete.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "DELETE",
            "https://api.example.test/customers/999",
        ),
        response=httpx.Response(404),
    )

    service = CustomerService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.delete_customer(customer_id)

    assert exc_info.value.response.status_code == 404

    api_client.delete.assert_called_once_with(
        "/customers/999",
    )


def test_delete_customer_raises_http_error_on_conflict():
    customer_id = 15

    api_client = Mock()
    api_client.delete.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "DELETE",
            "https://api.example.test/customers/15",
        ),
        response=httpx.Response(409),
    )

    service = CustomerService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.delete_customer(customer_id)

    assert exc_info.value.response.status_code == 409

    api_client.delete.assert_called_once_with(
        "/customers/15",
    )
