
import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        # User 1: Notifications enabled
        (
            {
                "id": 1,
                "username": "Fiona",
                "settings": {"notifications": True}
            },
            True
        ),

        # User 2: Settings missing
        (
            {
                "id": 2,
                "username": "James"
            },
            False
        ),

        # User 3: Notifications missing
        (
            {
                "id": 3,
                "username": "Mary",
                "settings": {}
            },
            False
        ),

        # User 4: Notifications explicitly disabled
        (
            {
                "id": 4,
                "username": "John",
                "settings": {"notifications": False}
            },
            False
        )
    ]
)
def test_is_notified(user, expected):
    assert is_notified(user) == expected
