from unittest.mock import Mock

import httpx
import pytest

from services.product import ProductService


def test_list_products_returns_product_list():
    products = [
        {"id": 1, "name": "Laptop"},
        {"id": 2, "name": "Mouse"},
    ]

    api_client = Mock()
    api_client.get.return_value = products

    service = ProductService(api_client)

    result = service.list_products()

    api_client.get.assert_called_once_with("/products")

    assert result == products


def test_list_products_returns_empty_list():
    api_client = Mock()
    api_client.get.return_value = []

    service = ProductService(api_client)

    result = service.list_products()

    api_client.get.assert_called_once_with("/products")

    assert result == []


def test_get_product_returns_product():
    product_id = 15

    product = {
        "id": product_id,
        "name": "Laptop",
    }

    api_client = Mock()
    api_client.get.return_value = product

    service = ProductService(api_client)

    result = service.get_product(product_id)

    api_client.get.assert_called_once_with(
        f"/products/{product_id}",
    )

    assert result == product


def test_get_product_raises_http_error_when_not_found():
    product_id = 999

    api_client = Mock()
    api_client.get.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "GET",
            "https://api.example.test/products/999",
        ),
        response=httpx.Response(404),
    )

    service = ProductService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.get_product(product_id)

    assert exc_info.value.response.status_code == 404

    api_client.get.assert_called_once_with("/products/999")


def test_create_product_returns_created_product():
    data = {
        "name": "Monitor",
        "description": "Monitor de 27 pulgadas",
        "price": 3500.00,
        "stock": 10,
    }

    created_product = {
        "id": 1,
        **data,
    }

    api_client = Mock()
    api_client.post.return_value = created_product

    service = ProductService(api_client)

    result = service.create_product(data)

    api_client.post.assert_called_once_with(
        "/products",
        json=data,
    )

    assert result == created_product


def test_create_product_raises_http_error_on_conflict():
    data = {
        "name": "Monitor",
        "description": "Monitor de 27 pulgadas",
        "price": 3500.00,
        "stock": 10,
    }

    api_client = Mock()
    api_client.post.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "POST",
            "https://api.example.test/products",
        ),
        response=httpx.Response(409),
    )

    service = ProductService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.create_product(data)

    assert exc_info.value.response.status_code == 409

    api_client.post.assert_called_once_with(
        "/products",
        json=data,
    )


def test_update_product_returns_updated_product():
    product_id = 15

    data = {
        "name": "Laptop actualizada",
        "price": 25000.00,
    }

    updated_product = {
        "id": product_id,
        "name": "Laptop actualizada",
        "description": "Laptop",
        "price": 25000.00,
        "stock": 10,
    }

    api_client = Mock()
    api_client.patch.return_value = updated_product

    service = ProductService(api_client)

    result = service.update_product(product_id, data)

    api_client.patch.assert_called_once_with(
        f"/products/{product_id}",
        json=data,
    )

    assert result == updated_product


def test_update_product_raises_http_error_when_not_found():
    product_id = 999

    data = {
        "name": "Laptop actualizada",
        "price": 25000.00,
    }

    api_client = Mock()
    api_client.patch.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "PATCH",
            "https://api.example.test/products/999",
        ),
        response=httpx.Response(404),
    )

    service = ProductService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.update_product(product_id, data)

    assert exc_info.value.response.status_code == 404

    api_client.patch.assert_called_once_with(
        "/products/999",
        json=data,
    )


def test_update_product_raises_http_error_on_conflict():
    product_id = 15

    data = {
        "name": "Laptop duplicada",
        "price": 25000.00,
    }

    api_client = Mock()
    api_client.patch.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "PATCH",
            "https://api.example.test/products/15",
        ),
        response=httpx.Response(409),
    )

    service = ProductService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.update_product(product_id, data)

    assert exc_info.value.response.status_code == 409

    api_client.patch.assert_called_once_with(
        "/products/15",
        json=data,
    )


def test_delete_product_returns_none():
    product_id = 15

    api_client = Mock()
    api_client.delete.return_value = None

    service = ProductService(api_client)

    result = service.delete_product(product_id)

    api_client.delete.assert_called_once_with(
        f"/products/{product_id}",
    )

    assert result is None


def test_delete_product_raises_http_error_when_not_found():
    product_id = 999

    api_client = Mock()
    api_client.delete.side_effect = httpx.HTTPStatusError(
        "Not Found",
        request=httpx.Request(
            "DELETE",
            "https://api.example.test/products/999",
        ),
        response=httpx.Response(404),
    )

    service = ProductService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.delete_product(product_id)

    assert exc_info.value.response.status_code == 404

    api_client.delete.assert_called_once_with("/products/999")


def test_delete_product_raises_http_error_on_conflict():
    product_id = 15

    api_client = Mock()
    api_client.delete.side_effect = httpx.HTTPStatusError(
        "Conflict",
        request=httpx.Request(
            "DELETE",
            "https://api.example.test/products/15",
        ),
        response=httpx.Response(409),
    )

    service = ProductService(api_client)

    with pytest.raises(httpx.HTTPStatusError) as exc_info:
        service.delete_product(product_id)

    assert exc_info.value.response.status_code == 409

    api_client.delete.assert_called_once_with("/products/15")
