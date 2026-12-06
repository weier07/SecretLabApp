# Подключаем библиотеку для работы с базой данных SQLite
import sqlite3

# Импортируем основной класс приложения Kivy
from kivy.app import App

# Импортируем Builder для загрузки интерфейса из файла kivy.kv
from kivy.lang import Builder

# Импортируем классы для создания экранов и управления ими
from kivy.uix.screenmanager import ScreenManager, Screen


# Класс экрана авторизации
class LoginScreen(Screen):

    # Метод для проверки логина и пароля пользователя
    def login_user(self):

        # Получаем логин из поля ввода на экране
        login = self.ids.login_input.text

        # Получаем пароль из поля ввода на экране
        password = self.ids.password_input.text

        # Подключаемся к базе данных users.db
        conn = sqlite3.connect('users.db')

        # Создаём курсор для выполнения SQL-запросов
        cursor = conn.cursor()

        # Ищем в таблице users пользователя с указанным логином и паролем
        # Знак ? используется для безопасной передачи значений в запрос
        cursor.execute(
            'SELECT * FROM users WHERE login = ? AND password = ?',
            (login, password)
        )

        # Получаем одну найденную запись из базы данных
        # Если пользователь не найден, вернётся None
        user = cursor.fetchone()

        # Закрываем соединение с базой данных
        conn.close()

        # Проверяем, найден ли пользователь
        if user:

            # Если найден, переключаемся на главное меню
            self.manager.current = 'menu'

        else:

            # Если пользователь не найден, выводим сообщение об ошибке
            self.ids.message.text = 'Неверный логин или пароль'

        # Сохраняем логин текущего пользователя в объекте приложения
        # Это позволит обращаться к нему с других экранов
        App.get_running_app().current_user = login

        # Переключаемся на главное меню
        self.manager.current = 'menu'


# Класс экрана регистрации
class RegisterScreen(Screen):

    # Метод для регистрации нового пользователя
    def register_user(self):

        # Получаем логин из поля регистрации
        login = self.ids.reg_login.text

        # Получаем пароль из поля регистрации
        password = self.ids.reg_password.text

        # Подключаемся к базе данных
        conn = sqlite3.connect('users.db')

        # Создаём курсор для выполнения SQL-запросов
        cursor = conn.cursor()

        # Пытаемся добавить нового пользователя в таблицу
        try:

            # Добавляем логин и пароль в таблицу users
            # Значения передаются отдельно от SQL-запроса
            cursor.execute(
                'INSERT INTO users (login,password) VALUES(?,?)',
                (login, password)
            )

            # Сохраняем изменения в базе данных
            conn.commit()

            # Выводим сообщение об успешной регистрации
            self.ids.reg_message.text = 'Регистрация успешна'

        # Обрабатываем ошибку, если такой логин уже существует
        except sqlite3.IntegrityError:

            # Выводим сообщение о том, что логин занят
            self.ids.reg_message.text = 'Такой логин уже существует'

        # Закрываем соединение с базой данных
        finally:
            conn.close()


# Класс главного меню приложения
class MainMenuScreen(Screen):

    # Метод приветствия пользователя
    def greet_agent(self):

        # Получаем логин пользователя из объекта приложения
        user = App.get_running_app().current_user

        # Выводим персональное приветствие в текстовое поле
        self.ids.info_label.text = f'Добро пожаловать в систему, агент {user}!'

    # Метод отображения информации об агенте
    def show_agent_info(self):

        # Получаем логин текущего пользователя
        user = App.get_running_app().current_user

        # Формируем и выводим информацию об агенте
        self.ids.info_label.text = (
            f'Информация: Агент {user} | Статус: Активен | '
            f'Отдел: Кибербезопасность'
        )

    # Метод отображения секретного задания
    def show_secret_mission(self):

        # Выводим текст секретной миссии
        self.ids.info_label.text = (
            'Секретная миссия: Расшифровать архив лаборатории до 00:00.'
        )

    # Метод проверки доступа
    def check_access(self):

        # Выводим сообщение об успешном прохождении проверки
        self.ids.info_label.text = (
            'Проверка пройдена: Уровень допуска — СЕКРЕТНО (Уровень 4).'
        )


# Главный класс приложения
class SecretLabApp(App):

    # Метод build запускается при старте приложения
    def build(self):

        # Подключаемся к базе данных users.db
        conn = sqlite3.connect('users.db')

        # Создаём курсор для выполнения SQL-запросов
        cursor = conn.cursor()

        # Создаём таблицу users, если она ещё не существует
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                login TEXT UNIQUE,
                password TEXT
            )
        ''')

        # Сохраняем изменения в базе данных
        conn.commit()

        # Закрываем соединение с базой данных
        conn.close()

        # Загружаем внешний вид приложения из файла kivy.kv
        # Интерфейс содержит описание экранов и элементов
        return Builder.load_file('kivy.kv')


# Создаём объект приложения и запускаем его
SecretLabApp().run()

        conn.close()
        return Builder.load_file('kivy.kv')

SecretLabApp().run()
