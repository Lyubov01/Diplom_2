# Diplom_2 Автоматизация тестов для Stellar Burgers

## Структура проекта
- data, файл содержащий ссылку, endpoints, и тексты ошибок
- conftest, файл, со держащий фикстурыьдля выполения тестоы
- Папка tests  с самими тестами, разделенная логически по эндпоинтам

### Установка и запуск

- Установка зависимостей `pip install -r requirements.txt`

- Запуск тестов `pytest -v`

- Запуск автотестов и создание отчета о тестировании в Allure `pytest --alluredir=allure_results`

- Показ отчета из результатов тестов `allure serve ./allure_results`

- Генерация отчета из результатов тестов `allure generate ./allure_results/ -o allure_report `