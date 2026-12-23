import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Заполнить данные покупателя")
    def fill_customer_info(self, first_name, last_name, postal_code):
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.POSTAL_CODE, postal_code)

    @allure.step("Продолжить оформление заказа")
    def continue_checkout(self):
        self.click(self.CONTINUE)

    @allure.step("Подтвердить заказ")
    def finish_order(self):
        self.click(self.FINISH)

    @allure.step("Получить сообщение об успешном заказе")
    def get_success_message(self):
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Получить сообщение об ошибке")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)