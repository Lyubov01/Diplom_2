import random
import pytest
import requests
from data import REGISTER_URL, INGREDIENTS_URL, USER_URL


def delete_user(access_token: str) -> None:
    """Удаляем пользователя по токену, если он есть"""
    if not access_token:
        return
    try:
        requests.delete(USER_URL, headers={"Authorization": access_token}, timeout=10)
    except requests.exceptions.RequestException:
        pass


@pytest.fixture(scope="session")
def ingredients_ids():
    """Список id ингредиентов, которые есть в системе"""
    resp = requests.get(INGREDIENTS_URL, timeout=10)
    assert resp.status_code == 200, f"Не получилось получить ингредиенты: {resp.text}"
    data = resp.json()
    ids = [item["_id"] for item in data["data"]]
    assert ids, "Список ингредиентов пуст"
    return ids


@pytest.fixture
def unique_user_data():
    """Уникальные данные пользователя"""
    number = random.randint(1_000_000, 9_999_999)
    email = f"test_{number}@example.com"
    return {
        "email": email,
        "password": "password123",
        "name": "TestUser",
    }


@pytest.fixture
def created_user(unique_user_data):
    """
    Создаём пользователя перед тестом
    и удаляем его после выполнения теста
    """
    resp = requests.post(REGISTER_URL, json=unique_user_data, timeout=10)
    assert resp.status_code == 200, f"Не удалось создать пользователя: {resp.text}"
    body = resp.json()
    assert body.get("success") is True

    access_token = body.get("accessToken")

    user = {
        "email": unique_user_data["email"],
        "password": unique_user_data["password"],
        "name": "TestUser",
    }

    yield {"user": user, "access_token": access_token}

    delete_user(access_token)


@pytest.fixture
def auth_headers(created_user):
    """Заголовок с авторизацией для удобства"""
    return {"Authorization": created_user["access_token"]}
