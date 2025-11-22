import random

def generate_unique_email() -> str:
    """Сгенерировать уникальный email."""
    number = random.randint(1_000_000, 9_999_999)
    return f"test_{number}@example.com"

def generate_unique_user_data() -> dict:
    """Сгенерировать уникальные данные пользователя."""
    email = generate_unique_email()
    return {
        "email": email,
        "password": "password123",
        "name": "TestUser",
    }