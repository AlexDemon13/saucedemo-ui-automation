import allure
import pytest


@allure.epic("SauceDemo")
@allure.feature("Каталог товаров")
class TestInventory:

    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Сортировка товаров по возрастанию цены")
    def test_sort_by_price(self, authorized_user):
        authorized_user.sort_by_price()
        prices = authorized_user.get_prices()

        with allure.step("Проверить порядок цен"):
            assert prices == sorted(prices), (
                f"Некорректная сортировка: {prices}"
            )