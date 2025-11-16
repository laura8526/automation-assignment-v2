import uuid
from pages.home_page import HomePage
from pages.account_page import AccountPage
from selenium.webdriver.common.by import By

def test_register_and_login_flow(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_my_account()
    account = AccountPage(browser)
    email = f"testuser+{uuid.uuid4().hex[:6]}@example.com"
    pwd = 'P@ssword123!'
    account.register(email, pwd)
    # After registration, Logout should be visible (user logged in)
    assert account.is_logged_in(), 'User should be logged in after registration'
    # Logout then login again
    logout = browser.find_elements(By.LINK_TEXT, 'Logout')
    if logout:
        logout[0].click()
    home.go_to_my_account()
    account.login(email, pwd)
    assert account.is_logged_in(), 'User should be logged in after login'
