
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_get_products():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    # Check the response status
    assert response.status_code == 200

    # Convert response to JSON
    data = response.json()

    # Check total products
    assert isinstance(data["total"], (int, float))
    assert data["total"] > 0

    # Check the first product
    first_product = data["data"][0]

    assert first_product["name"]
    assert first_product["price"] is not None
