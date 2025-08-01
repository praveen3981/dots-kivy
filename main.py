from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import requests

class DotsLoginScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        self.username = TextInput(hint_text='Email / Phone')
        self.password = TextInput(hint_text='Password', password=True)
        self.login_btn = Button(text='Login', on_press=self.login)

        self.add_widget(self.username)
        self.add_widget(self.password)
        self.add_widget(self.login_btn)

    def login(self, instance):
        data = {
            "username": self.username.text,
            "password": self.password.text
        }
        try:
            response = requests.post("https://dots.onrender.com/login", data=data)
            if response.status_code == 200:
                print("✅ Login Success")
            else:
                print("❌ Login Failed")
        except Exception as e:
            print("⚠️ Error:", e)

class DotsApp(App):
    def build(self):
        return DotsLoginScreen()

DotsApp().run()
