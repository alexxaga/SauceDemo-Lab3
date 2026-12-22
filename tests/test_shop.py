import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_test import BaseTest


@pytest.mark.regression
class TestShop(BaseTest):
    @pytest.mark.smoke
    def test_login(self, driver, request):
        self.login(driver)
        expected = 'Wrong title' if request.config.getoption('--demo-failure') else 'Products'
        assert self.find(driver, (By.CLASS_NAME, 'title')).text == expected

    @pytest.mark.smoke
    def test_add_to_cart(self, driver):
        self.login(driver)
        self.click(driver, (By.ID, 'add-to-cart-sauce-labs-backpack'))
        assert self.find(driver, (By.CLASS_NAME, 'shopping_cart_badge')).text == '1'
        self.click(driver, (By.CLASS_NAME, 'shopping_cart_link'))
        assert self.find(driver, (By.CLASS_NAME, 'inventory_item_name')).text == 'Sauce Labs Backpack'

    def test_remove_from_cart(self, driver):
        self.login(driver)
        self.click(driver, (By.ID, 'add-to-cart-sauce-labs-backpack'))
        self.click(driver, (By.ID, 'remove-sauce-labs-backpack'))
        assert not driver.find_elements(By.CLASS_NAME, 'shopping_cart_badge')

    def test_sort_price(self, driver):
        self.login(driver)
        Select(self.find(driver, (By.CLASS_NAME, 'product_sort_container'))).select_by_value('lohi')
        prices = [float(e.text.replace('$', '')) for e in driver.find_elements(By.CLASS_NAME, 'inventory_item_price')]
        assert prices and prices == sorted(prices)

    def test_logout(self, driver):
        self.login(driver)
        self.click(driver, (By.ID, 'react-burger-menu-btn'))
        self.click(driver, (By.ID, 'logout_sidebar_link'))
        assert self.find(driver, (By.ID, 'login-button')).is_displayed()
