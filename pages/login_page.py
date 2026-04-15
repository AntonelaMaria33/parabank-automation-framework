from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://parabank.parasoft.com/parabank"

    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, 'input[value="Log In"]')
    WELCOME_MESSAGE = (By.CSS_SELECTOR, "p.smallText")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "p.error")

    def open_login_page(self):
        self.open(self.URL)

    def login(self, username, password):
        self.type(*self.USERNAME_INPUT, text=username)
        self.type(*self.PASSWORD_INPUT, text=password)

        user_value = self.find(*self.USERNAME_INPUT).get_attribute("value")
        pass_value = self.find(*self.PASSWORD_INPUT).get_attribute("value")

        print("username enviado:", username)
        print("password enviado:", password)

        self.click(*self.LOGIN_BUTTON)

    def get_welcome_message(self):
        return self.get_text(*self.WELCOME_MESSAGE)
    
    def get_error_message(self):
        return self.get_text(*self.ERROR_MESSAGE)