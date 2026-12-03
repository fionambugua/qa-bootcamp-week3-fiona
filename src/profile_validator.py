
# Test users

user1 = {
    "id": 1,
    "username": "Fiona",
    "settings": {
        "notifications": True
    }
}

user2 = {
    "id": 2,
    "username": "James"
}

user3 = {
    "id": 3,
    "username": "Mary",
    "settings": {}
}


# Notification validator

def is_notified(user):
    settings = user.get("settings")

    if settings is None:
        return False

    notifications = settings.get("notifications")

    if notifications is None:
        return False

    return notifications


# Print results

print(f"{user1['username']}: {is_notified(user1)}")
print(f"{user2['username']}: {is_notified(user2)}")
print(f"{user3['username']}: {is_notified(user3)}")
