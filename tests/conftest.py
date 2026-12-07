
import pytest
import requests
import sqlite3
from pathlib import Path

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def sample_data():
    print("Setting up")
    yield "Hello QA"
    print("Cleaning up")


@pytest.fixture
def cart():
    # Setup: create a new cart
    response = requests.post(
        f"{BASE_URL}/carts",
        timeout=10
    )

    assert response.status_code in (200, 201)

    cart_id = response.json()["id"]

    # Give the cart ID to the test
    yield cart_id

    # Teardown: delete the cart after the test
    requests.delete(
        f"{BASE_URL}/carts/{cart_id}",
        timeout=10
    )


@pytest.fixture
def db():
    # Locate the database from the project root
    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"

    assert db_path.exists(), f"Database not found: {db_path}"

    # Open the database in read-only mode
    connection = sqlite3.connect(
        f"file:{db_path}?mode=ro",
        uri=True
    )

    yield connection

    # Close the connection after the test
    connection.close()
