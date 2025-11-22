import requests
import allure

from urls import ORDERS_URL
from messages import MSG_INGREDIENTS_REQUIRED



@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorised_with_ingredients(self, auth_headers, ingredients_ids):
       
        payload = {"ingredients": ingredients_ids[:2]}

        with allure.step("Отправляем запрос на создание заказа с авторизацией"):
            resp = requests.post(ORDERS_URL, json=payload, headers=auth_headers, timeout=10)

        assert resp.status_code == 200
        body = resp.json()

        assert body.get("success") is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации (с ингредиентами)")
    def test_create_order_unauthorised(self, ingredients_ids):
        payload = {"ingredients": ingredients_ids[:2]}

        with allure.step("Отправляем запрос на создание заказа без авторизации"):
            resp = requests.post(ORDERS_URL, json=payload, timeout=10)

        assert resp.status_code == 200
        body = resp.json()

        assert body.get("success") is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_without_ingredients(self, auth_headers):
        payload = {"ingredients": []}

        with allure.step("Отправляем запрос на создание заказа с авторизацией и без ингридиентов"):
            resp = requests.post(ORDERS_URL, json=payload, headers=auth_headers, timeout=10)

        assert resp.status_code == 400
        body = resp.json()

        assert body.get("success") is False
        assert body.get("message") == MSG_INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_wrong_ingredient_hash(self, auth_headers, ingredients_ids):
        invalid_id = "12345"
        payload = {"ingredients": [ingredients_ids[0], invalid_id]}

        with allure.step("Отправляем запрос на создание заказа с неверным хешем ингридиента"):
            resp = requests.post(ORDERS_URL, json=payload, headers=auth_headers, timeout=10)

        assert resp.status_code == 500
