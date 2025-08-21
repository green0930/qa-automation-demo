import re
import requests
import pytest

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"
USER_URL = "https://jsonplaceholder.typicode.com/users"

def is_valid_email(email):
    return re.match(EMAIL_REGEX, email) is not None

def test_all_active_users_have_valid_emails():
    response = requests.get(USER_URL)
    response.raise_for_status()
    users = response.json()

    for i, user in enumerate(users):
        user["is_active"] = (i % 2 == 0)

    active_users = [user for user in users if user["is_active"]]

    for user in active_users:
        assert is_valid_email(user["email"]), f"Invalid email: {user['email']})"