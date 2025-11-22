BASE_URL = 'https://stellarburgers.education-services.ru/api'

REGISTER_URL = f"{BASE_URL}/auth/register" #создание пользователя.регистрация
LOGIN_URL = f"{BASE_URL}/auth/login" #после регистрации авторизация
ORDERS_URL = f"{BASE_URL}/orders" #создание заказа
INGREDIENTS_URL = f"{BASE_URL}/ingredients" #данные об ингридиента
USER_URL = f"{BASE_URL}/auth/user" 