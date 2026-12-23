import allure
import pytest

from pages.cart_page import CartPage


@allure.epic("SauceDemo")
@allure.feature("Корзина")
class TestCart:

    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.title("Добавление товара в корзину")
    def test_add_product(self, driver, authorized_user):
        authorized_user.add_backpack()

        with allure.step("Проверить счётчик товаров"):
            assert authorized_user.get_cart_count() == 1

        authorized_user.open_cart()
        cart_page = CartPage(driver)

        with allure.step("Проверить название товара"):
            assert cart_page.get_item_name() == "Sauce Labs Backpack"

    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Удаление товара из корзины")
    def test_remove_product(self, driver, authorized_user):
        authorized_user.add_backpack()
        authorized_user.open_cart()

        cart_page = CartPage(driver)

        with allure.step("Проверить наличие товара"):
            assert cart_page.get_item_name() == "Sauce Labs Backpack"

        cart_page.remove_backpack()

        assert cart_page.is_empty()