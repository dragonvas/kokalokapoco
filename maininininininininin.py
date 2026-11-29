from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.uix.label import Label
from kivy.lang import Builder
import sqlite3

conn = sqlite3.connect('users.db')
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        login TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
)
""")
conn.commit()

class LoginScreen(Screen):
    def login_user(self):
        login = self.ids.login_input.text
        password = self.ids.password_input.text
        cursor.execute("SELECT * FROM users WHERE login = ? AND password = ?", (login,password))
        user = cursor.fetchone()

        if user != None:
            self.manager.current = "mainmenu"
        else:
            self.ids.message.text = "Неверный логин или пароль."
class RegisterScreen(Screen):
    def register_user(self):
        login = self.ids.reg_login.text
        password = self.ids.reg_password.text
        try:
            cursor.execute('INSERT INTO users (login, password) VALUES(?, ?)', (login,password))
            conn.commit()
            self.ids.reg_message.text = 'Успешная регистрация'
            self.manager.current = "mainmenu"
        except sqlite3.IntegrityError:
            self.ids.reg_message.text = 'Логин уже существует'

class MainMenuScreen(Screen):
    pass
class ProjectApp(App):
    def build(self):
        return Builder.load_file("ne_pridumal_nazvanie.kv")
ProjectApp().run()
