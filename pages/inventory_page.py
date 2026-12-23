import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):

    SORT = (By.CLASS_NAME, "product_sort_container")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    @allure.step("Отсортировать товары по возрастанию цены")
    def sort_by_price(self):
        element = self.wait.until(
            EC.element_to_be_clickable(self.SORT)
        )
        Select(element).select_by_value("lohi")

    @allure.step("Получить цены товаров")
    def get_prices(self):
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.PRICES)
        )
        return [
            float(element.text.replace("$", ""))
            for element in elements
        ]

    @allure.step("Добавить рюкзак в корзину")
    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    @allure.step("Получить количество товаров в корзине")
    def get_cart_count(self):
        return int(self.get_text(self.CART_BADGE))

    @allure.step("Открыть корзину")
    def open_cart(self):
        self.click(self.CART)
        self.wait.until(EC.url_contains("cart.html"))

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    @allure.step("Открыть меню пользователя")
    def open_menu(self):
        self.click(self.MENU_BUTTON)
        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_LINK)
        )

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.open_menu()
        self.click(self.LOGOUT_LINK)
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "login-button")
            )
        )
