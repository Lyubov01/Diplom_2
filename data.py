BASE_URL = 'https://stellarburgers.education-services.ru/api'

REGISTER_URL = f"{BASE_URL}/auth/register" #создание пользователя.регистрация
LOGIN_URL = f"{BASE_URL}/auth/login" #после регистрации авторизация
ORDERS_URL = f"{BASE_URL}/orders" #создание заказа
INGREDIENTS_URL = f"{BASE_URL}/ingredients" #данные об ингридиента
USER_URL = f"{BASE_URL}/auth/user" 

# Ответ API
MSG_USER_ALREADY_EXISTS = "User already exists"
MSG_REQUIRED_FIELDS = "Email, password and name are required fields"
MSG_WRONG_DATA = "email or password are incorrect"
MSG_UNAUTHORISED = "You should be authorised"
MSG_INGREDIENTS_REQUIRED = "Ingredient ids must be provided"