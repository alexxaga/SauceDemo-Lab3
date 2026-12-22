import pytest
from selenium.webdriver.common.by import By
from .base_test import BaseTest
from .data import LOGIN_DATA


@pytest.mark.regression
class TestLoginData(BaseTest):
    @pytest.mark.parametrize('user,success,timeout', LOGIN_DATA)
    def test_login_data(self, driver, user, success, timeout):
        self.login(driver, user, timeout, success)
        if not success:
            assert self.find(driver, (By.CSS_SELECTOR, '[data-test="error"]')).text == 'Epic sadface: Sorry, this user has been locked out.'
        else:
            assert self.find(driver, (By.CLASS_NAME, 'title')).text == 'Products'
            if user == 'problem_user':
                images = [e.get_attribute('src') for e in driver.find_elements(By.CSS_SELECTOR, '.inventory_item_img img')]
                assert len(images) > 1 and len(set(images)) < len(images)
