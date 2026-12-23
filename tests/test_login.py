import os

import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage


@allure.epic("SauceDemo")
@allure.feature("Авторизация")
class TestLogin:

    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.title("Успешная авторизация")
    def test_successful_login(self, driver, base_url):
        page = LoginPage(driver)
        page.open_login_page(base_url)
        page.login(
            os.getenv("STANDARD_USER"),
            os.getenv("PASSWORD")
        )

        with allure.step("Проверить переход в каталог товаров"):
            assert WebDriverWait(driver, 10).until(
                EC.url_contains("inventory.html")
            )

    @pytest.mark.negative
    @allure.title("Авторизация с неверным паролем")
    def test_invalid_password(self, driver, base_url):
        page = LoginPage(driver)
        page.open_login_page(base_url)
        page.login(
            os.getenv("STANDARD_USER"),
            "wrong_password"
        )

        with allure.step("Проверить сообщение об ошибке"):
            assert page.get_error_message() == (
                "Epic sadface: Username and password "
                "do not match any user in this service"
            )

    @pytest.mark.negative
    @allure.title("Авторизация заблокированного пользователя")
    def test_locked_user(self, driver, base_url):
        page = LoginPage(driver)
        page.open_login_page(base_url)
        page.login(
            os.getenv("LOCKED_USER"),
            os.getenv("PASSWORD")
        )

        with allure.step("Проверить сообщение о блокировке"):
            assert page.get_error_message() == (
                "Epic sadface: Sorry, this user has been locked out."
            )

    @pytest.mark.negative
    @allure.title("Авторизация с пустыми полями")
    def test_empty_fields(self, driver, base_url):
        page = LoginPage(driver)
        page.open_login_page(base_url)
        page.login("", "")

        with allure.step("Проверить обязательность логина"):
            assert page.get_error_message() == (
                "Epic sadface: Username is required"
            )

    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, authorized_user):
        authorized_user.logout()

        with allure.step("Проверить возврат на страницу авторизации"):
            assert WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(
                    LoginPage.LOGIN_BUTTON
                )
            )