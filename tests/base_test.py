from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BaseTest:
    def find(self, driver, locator, timeout=10):
        return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))

    def click(self, driver, locator, timeout=10):
        WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator)).click()

    def login(self, driver, user='standard_user', timeout=10, success=True):
        self.find(driver, (By.ID, 'user-name')).send_keys(user)
        self.find(driver, (By.ID, 'password')).send_keys('secret_sauce')
        self.click(driver, (By.ID, 'login-button'))
        if success:
            self.find(driver, (By.CLASS_NAME, 'inventory_list'), timeout)
