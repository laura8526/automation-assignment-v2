from selenium.webdriver.common.by import By
from utils.waits import wait_for_element, wait_for_text

class CartPage:
    CART_ROWS = (By.CSS_SELECTOR, 'tr.cart_item')
    EMPTY_CART_MSG = (By.CSS_SELECTOR, 'p.no-items, .cart-empty')  # possible selectors for empty cart message
    REMOVE_BTN = (By.CLASS_NAME, 'remove')

    def __init__(self, driver):
        self.driver = driver

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ROWS)
    def remove_all_items(self):
        # click all remove links
        removes = self.driver.find_elements(*self.REMOVE_BTN)
        for r in removes:
            try:
                r.click()
            except Exception:
                pass
    def is_cart_empty(self):
        # consider empty if rows are zero or empty cart message present
        rows = self.get_cart_items()
        if len(rows) == 0:
            return True
        # or check for empty cart message
        elems = self.driver.find_elements(*self.EMPTY_CART_MSG)
        return len(elems) > 0
