from selenium.webdriver.common.by import By
from utils.waits import wait_for_element

class AddressPage:
    ADDRESSES_LINK = (By.LINK_TEXT, 'Addresses')
    BILLING_EDIT = (By.XPATH, "//h3[contains(.,'Billing Address')]/following::a[contains(text(),'Edit')]")
    SAVE_BUTTON = (By.NAME, 'save_address')

    def __init__(self, driver):
        self.driver = driver

    def go_to_addresses(self):
        wait_for_element(self.driver, self.ADDRESSES_LINK).click()

    def add_billing_address(self, first='John', last='Doe', company='', street='221B Baker St', city='London', postcode='NW16XE', phone='9999999999', email='john@example.com'):
        wait_for_element(self.driver, self.BILLING_EDIT).click()
        # fill fields robustly (use ids when present)
        fields = {
            'billing_first_name': first,
            'billing_last_name': last,
            'billing_company': company,
            'billing_address_1': street,
            'billing_city': city,
            'billing_postcode': postcode,
            'billing_phone': phone,
            'billing_email': email
        }
        for fid, val in fields.items():
            el = wait_for_element(self.driver, (By.ID, fid))
            el.clear()
            el.send_keys(val)
        wait_for_element(self.driver, self.SAVE_BUTTON).click()

    def get_billing_address_text(self):
        el = wait_for_element(self.driver, (By.XPATH, "//h3[contains(.,'Billing Address')]/following::address[1]"))
        return el.text
