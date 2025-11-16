from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from utils.waits import wait_for_clickable, wait_for_element

class ShopPage:
    PRODUCT_ADD_BTN = (By.XPATH, "//a[contains(@class,'add_to_cart_button') and contains(text(),'Add to basket')]")
    PRODUCTS_GRID = (By.CSS_SELECTOR, 'ul.products li')

    def __init__(self, driver):
        self.driver = driver

    def add_first_product_to_cart(self):
        # Ensure products are present, then click first add button
        products = self.driver.find_elements(*self.PRODUCTS_GRID)
        if not products:
            raise NoSuchElementException('No products found on shop page')
        # Click add button inside the first product element
        add_btn = products[0].find_element(By.XPATH, ".//a[contains(@class,'add_to_cart_button')]")
        wait_for_clickable(self.driver, (By.XPATH, ".//a[contains(@class,'add_to_cart_button') and contains(text(),'Add to basket')]")).click()
    def go_to_cart(self):
        # cart link is in header
        from pages.home_page import HomePage
        HomePage(self.driver).go_to_cart()
