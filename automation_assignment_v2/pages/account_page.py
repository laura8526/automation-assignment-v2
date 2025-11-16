from selenium.webdriver.common.by import By
from utils.waits import wait_for_element, wait_for_text

class AccountPage:
    REG_EMAIL = (By.ID, 'reg_email')
    REG_PASSWORD = (By.ID, 'reg_password')
    REG_BUTTON = (By.NAME, 'register')
    LOGIN_USER = (By.ID, 'username')
    LOGIN_PWD = (By.ID, 'password')
    LOGIN_BUTTON = (By.NAME, 'login')
    LOGOUT_LINK = (By.LINK_TEXT, 'Logout')
    ERROR_NOTICE = (By.CSS_SELECTOR, 'ul.woocommerce-error li, .woocommerce-error')

    def __init__(self, driver):
        self.driver = driver

    def register(self, email, password):
        wait_for_element(self.driver, self.REG_EMAIL).clear()
        wait_for_element(self.driver, self.REG_EMAIL).send_keys(email)
        wait_for_element(self.driver, self.REG_PASSWORD).clear()
        wait_for_element(self.driver, self.REG_PASSWORD).send_keys(password)
        wait_for_element(self.driver, self.REG_BUTTON).click()

    def login(self, email, password):
        wait_for_element(self.driver, self.LOGIN_USER).clear()
        wait_for_element(self.driver, self.LOGIN_USER).send_keys(email)
        wait_for_element(self.driver, self.LOGIN_PWD).clear()
        wait_for_element(self.driver, self.LOGIN_PWD).send_keys(password)
        wait_for_element(self.driver, self.LOGIN_BUTTON).click()

    def is_logged_in(self):
        els = self.driver.find_elements(*self.LOGOUT_LINK)
        return len(els) > 0

    def get_error_message(self):
        els = self.driver.find_elements(*self.ERROR_NOTICE)
        return '\n'.join([e.text for e in els]) if els else ''
