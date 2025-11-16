from selenium.webdriver.common.by import By
from utils.waits import wait_for_element

class HomePage:
    URL = 'https://practice.automationtesting.in/'
    SHOP_LINK = (By.LINK_TEXT, 'Shop')
    ACCOUNT_LINK = (By.LINK_TEXT, 'My Account')
    CART_LINK = (By.CSS_SELECTOR, 'a.wpmenucart-contents')

    def __init__(self, driver):
        self.driver = driver

    def load(self, base_url=None):
        self.driver.get(base_url or self.URL)
    def go_to_shop(self):
        wait_for_element(self.driver, self.SHOP_LINK).click()
    def go_to_my_account(self):
        wait_for_element(self.driver, self.ACCOUNT_LINK).click()
    def go_to_cart(self):
        wait_for_element(self.driver, self.CART_LINK).click()
