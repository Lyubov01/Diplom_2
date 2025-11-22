import pytest
import requests
import allure

from urls import REGISTER_URL
from messages import MSG_USER_ALREADY_EXISTS, MSG_REQUIRED_FIELDS


@allure.suite("Создание пользователя")
class TestUserRegistration:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, unique_user_data):
        
        with allure.step("Отправляем запрос на создание пользователя"):
            resp = requests.post(REGISTER_URL, json=unique_user_data, timeout=10)

        assert resp.status_code == 200
        body = resp.json()

        assert body.get("success") is True
        assert body["user"]["email"] == unique_user_data["email"]
        assert "accessToken" in body
        assert "refreshToken" in body

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, created_user):
        user_data = created_user["user"]

        with allure.step("Отправляем запрос на повторную регистрацию существующего пользователя"):
            resp = requests.post(REGISTER_URL, json=user_data, timeout=10)

        assert resp.status_code == 403
        body = resp.json()

        assert body.get("success") is False
        assert body.get("message") == MSG_USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без одного обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, unique_user_data, missing_field):
        payload = unique_user_data.copy()
        payload.pop(missing_field)

        with allure.step("Отправляем запрос на создание пользователя без обязательного поля"):
            resp = requests.post(REGISTER_URL, json=payload, timeout=10)

        assert resp.status_code == 403
        body = resp.json()

        assert body.get("success") is False
        assert body.get("message") == MSG_REQUIRED_FIELDS
