
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_cart_is_created(cart):
    response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert response.status_code == 200
