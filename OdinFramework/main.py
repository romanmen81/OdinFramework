
import requests
from faker import Faker

# 1. Базовый класс для тестов с общими методами
class BaseTest:
    # Базовый URL API PetStore
    base_url = 'https://petstore.swagger.io/v2'

    # Метод отправки HTTP-запросов (поддерживает разные методы, например GET, POST и т.д.)
    def send_request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"  # Формируем полный URL, добавляя endpoint к базовому
        response = requests.request(method, url, **kwargs)  # Выполняем запрос
        return response  # Возвращаем объект ответа

# 2. Создание экземпляра Faker для генерации случайных тестовых данных
faker = Faker()

# Функция для генерации случайных данных для нового пользователя
def generate_user_data():
    return {
        "id": faker.random_int(min=1, max=100000),  # случайный ID
        "username": faker.user_name(),  # уникальное имя пользователя
        "firstName": faker.first_name(),  # имя
        "lastName": faker.last_name(),  # фамилия
        "email": faker.email(),  # email
        "password": faker.password(),  # пароль
        "phone": faker.phone_number(),  # номер телефона
        "userStatus": 1  # статус пользователя (например, активен)
    }

# 3-5. Класс, содержащий методы для взаимодействия с API PetStore
class PetStoreTest(BaseTest):

    # Создание нового пользователя посредством POST-запроса
    def create_user(self, user_data):
        response = self.send_request('POST', '/user', json=user_data)
        return response

    # Вход пользователя в систему (авторизация), GET-запрос с параметрами в URL
    def login_user(self, username, password):
        response = self.send_request('GET', f'/user/login?username={username}&password={password}')
        return response

    # Выход пользователя из системы (logout)
    def logout_user(self):
        response = self.send_request('GET', '/user/logout')
        return response

    # Обновление данных пользователя через PUT-запрос
    def update_user(self, username, updated_data):
        response = self.send_request('PUT', f'/user/{username}', json=updated_data)
        return response

    # Удаление пользователя по имени через DELETE-запрос
    def delete_user(self, username):
        response = self.send_request('DELETE', f'/user/{username}')
        return response

# 6. Функция для формирования текста отчета по выполненным тестам
def create_test_report(results):
    report = "\n--- Отчет о выполнении тестов ---\n"
    for test_name, result in results.items():
        report += f"{test_name}: {result['status']}\n"
        if 'detail' in result:
            report += f"  Подробнее: {result['detail']}\n"
    return report

# Основной блок выполнения тестов
if __name__ == "__main__":
    # Создаем экземпляр класса тестирования
    test_instance = PetStoreTest()
    results = {}  # словарь для хранения результатов каждого теста

    # Генерируем случайные данные для нового пользователя
    user_data = generate_user_data()
    username = user_data['username']
    password = user_data['password']

    # 1. Создание пользователя
    resp_create = test_instance.create_user(user_data)
    if resp_create.status_code == 200:
        # Запрос прошел успешно, сохраняем результат
        create_result = {'status': 'Успех', 'detail': resp_create.json()}
    else:
        # Ошибка при создании, сохраняем код ошибки и текст ответа
        create_result = {'status': f'Ошибка {resp_create.status_code}', 'detail': resp_create.text}
    results['Создать пользователя'] = create_result

    # 2. Вход пользователя в систему
    resp_login = test_instance.login_user(username, password)
    if resp_login.status_code == 200:
        login_result = {'status': 'Успех', 'detail': resp_login.json()}
    else:
        login_result = {'status': f'Ошибка {resp_login.status_code}', 'detail': resp_login.text}
    results['Войти в систему'] = login_result

    # 3. Выход пользователя
    resp_logout = test_instance.logout_user()
    if resp_logout.status_code == 200:
        logout_result = {'status': 'Успех', 'detail': resp_logout.text}
    else:
        logout_result = {'status': f'Ошибка {resp_logout.status_code}', 'detail': resp_logout.text}
    results['Выйти из системы'] = logout_result

    # 4. Обновление данных пользователя
    # Создаем новые данные, например, меняем имя и статус
    updated_data = {
        "id": user_data["id"],  # оставляем старый ID
        "username": user_data["username"],  # имя пользователя без изменений
        "firstName": "ОбновленноеИмя",  # обновленное имя
        "lastName": user_data["lastName"],  # фамилия без изменений
        "email": user_data["email"],  # email
        "password": user_data["password"],  # пароль
        "phone": user_data["phone"],  # телефон
        "userStatus": 2  # новый статус пользователя (например, активен или другой статус)
    }
    resp_update = test_instance.update_user(username, updated_data)
    if resp_update.status_code == 200:
        update_result = {'status': 'Успех', 'detail': resp_update.json()}
    else:
        update_result = {'status': f'Ошибка {resp_update.status_code}', 'detail': resp_update.text}
    results['Обновить пользователя'] = update_result

    # 5. Удаление пользователя
    resp_delete = test_instance.delete_user(username)
    if resp_delete.status_code == 200:
        delete_result = {'status': 'Успех', 'detail': resp_delete.text}
    else:
        delete_result = {'status': f'Ошибка {resp_delete.status_code}', 'detail': resp_delete.text}
    results['Удалить пользователя'] = delete_result

    # 6. Создаем и выводим итоговый отчет о выполненных тестах
    print(create_test_report(results))
