import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_test import BaseTest


@pytest.mark.regression
class TestNew(BaseTest):
    def test_sort_name(self, driver):
        self.login(driver)
        Select(self.find(driver, (By.CLASS_NAME, 'product_sort_container'))).select_by_value('za')
        names = [e.text for e in driver.find_elements(By.CLASS_NAME, 'inventory_item_name')]
        assert names and names == sorted(names, reverse=True)

    def test_checkout(self, driver):
        self.login(driver)
        self.click(driver, (By.ID, 'add-to-cart-sauce-labs-backpack'))
        self.click(driver, (By.CLASS_NAME, 'shopping_cart_link'))
        self.click(driver, (By.ID, 'checkout'))
        for field, value in [('first-name', 'Test'), ('last-name', 'User'), ('postal-code', '12345')]:
            self.find(driver, (By.ID, field)).send_keys(value)
        self.click(driver, (By.ID, 'continue'))
        self.click(driver, (By.ID, 'finish'))
        assert self.find(driver, (By.CLASS_NAME, 'complete-header')).text == 'Thank you for your order!'
