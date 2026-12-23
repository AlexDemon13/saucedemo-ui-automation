import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.epic("SauceDemo")
@allure.feature("Оформление заказа")
class TestCheckout:

    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.title("Успешное оформление заказа")
    def test_successful_checkout(self, driver, authorized_user):
        authorized_user.add_backpack()
        authorized_user.open_cart()

        cart_page = CartPage(driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_customer_info(
            "Alexander",
            "Lapshin",
            "603000"
        )
        checkout_page.continue_checkout()
        checkout_page.finish_order()

        with allure.step("Проверить успешное оформление заказа"):
            assert checkout_page.get_success_message() == (
                "Thank you for your order!"
            )

    @pytest.mark.negative
    @pytest.mark.regression
    @allure.title("Оформление заказа без обязательных данных")
    def test_checkout_empty_fields(self, driver, authorized_user):
        authorized_user.add_backpack()
        authorized_user.open_cart()

        cart_page = CartPage(driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.continue_checkout()

        with allure.step("Проверить обязательность имени"):
            assert checkout_page.get_error_message() == (
                "Error: First Name is required"
            )