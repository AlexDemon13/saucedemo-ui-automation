import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Открыть страницу авторизации")
    def open_login_page(self, url):
        self.open(url)

    @allure.step("Ввести логин: {username}")
    def enter_username(self, username):
        self.fill(self.USERNAME, username)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.fill(self.PASSWORD, password)

    @allure.step("Нажать кнопку Login")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Получить сообщение об ошибке")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)