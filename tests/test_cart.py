import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def get_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]
    return products[0]["id"]


def test_add_product_to_cart(cart):
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code in (200, 201)

    # Confirm the product was added to the cart
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_items = cart_response.json()["cart_items"]

    assert any(
        item["product_id"] == product_id
        for item in cart_items
    )
@pytest.mark.xfail(
    strict=True,
    reason="Observed API mismatch: valid cart exists, but adding a product without quantity returns 404 instead of expected 422."
)

def test_add_product_without_quantity(cart):
    product_id = get_product_id()

    # Check whether the cart exists before adding a product
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    print("Cart status:", cart_response.status_code)
    print("Cart response:", cart_response.text)

    # Attempt to add a product without quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id
        },
        timeout=10
    )

    print("Product ID:", product_id)
    print("Add product status:", response.status_code)
    print("Add product response:", response.text)

    assert response.status_code == 422
    assert "quantity" in response.text.lower()
