from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.uix.label import Label
from kivy.lang import Builder


class LoginScreen(Screen):
    pass
class RegisterScreen(Screen):
    pass
class MainMenuScreen(Screen):
    pass
class SecretLabApp(App):
    def build(self):
        return Builder.load_file("Secretna_laba.kv")
SecretLabApp().run()