import requests
import allure
from data import LOGIN_URL, MSG_WRONG_DATA


@allure.suite("Логин пользователя")
class TestUserLogin:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user(self, created_user):
        user_data = {
            "email": created_user["user"]["email"],
            "password": created_user["user"]["password"],
        }

        resp = requests.post(LOGIN_URL, json=user_data, timeout=10)

        assert resp.status_code == 200
        body = resp.json()

        assert body.get("success") is True
        assert body["user"]["email"] == user_data["email"]
        assert "accessToken" in body
        assert "refreshToken" in body

    @allure.title("Вход с неверным логином и паролем")
    def test_login_wrong_credentials(self):
        user_data = { "email": "not_existing_user@example.com","password": "wrong_password"}

        resp = requests.post(LOGIN_URL, json=user_data, timeout=10)

        assert resp.status_code == 401
        body = resp.json()

        assert body.get("success") is False
        assert body.get("message") == MSG_WRONG_DATA
