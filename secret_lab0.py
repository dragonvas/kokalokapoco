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
        conn.commit()
        if user:
            self.manager.current = "mainmenu"
        else:
            self.ids.message.text = "Неверный логин или пароль."
class RegisterScreen(Screen):
    def reg_user(self):
        login = self.ids.reg_login.text
        password = self.ids.reg_password.text
        cursor.execute('INSERT INTO users(login, password) VALUES(?, ?)', (login,password))
        conn.commit()
        self.ids.reg_message.text = 'Успешная регистрация'
class MainMenuScreen(Screen):
    pass
class SecretLabApp(App):
    def build(self):
        return Builder.load_file("Secretna_laba.kv")
SecretLabApp().run()
