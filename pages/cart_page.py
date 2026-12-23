import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):

    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")
    CART_ITEM = (By.CLASS_NAME, "cart_item")

    @allure.step("Получить название товара в корзине")
    def get_item_name(self):
        return self.get_text(self.ITEM_NAME)

    @allure.step("Удалить рюкзак из корзины")
    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)

    @allure.step("Проверить, что корзина пуста")
    def is_empty(self):
        return self.wait.until(
            EC.invisibility_of_element_located(self.CART_ITEM)
        )

    CHECKOUT_BUTTON = (By.ID, "checkout")

    @allure.step("Перейти к оформлению заказа")
    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        self.wait.until(
            EC.url_contains("checkout-step-one")
        )
