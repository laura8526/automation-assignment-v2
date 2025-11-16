import uuid
from pages.home_page import HomePage
from pages.account_page import AccountPage
from pages.shop_page import ShopPage
from pages.cart_page import CartPage

def test_register_with_invalid_email_shows_error(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_my_account()
    account = AccountPage(browser)
    account.register('invalid-email', 'SomePass123!')
    err = account.get_error_message()
    assert 'valid email' in err.lower() or err != '', 'Expected error message for invalid email during registration'

def test_register_with_weak_password_shows_error(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_my_account()
    account = AccountPage(browser)
    email = f"badpass+{uuid.uuid4().hex[:4]}@example.com"
    account.register(email, '123')
    err = account.get_error_message()
    assert err != '', 'Expected an error message when registering with weak/short password'

def test_login_with_wrong_password(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_my_account()
    account = AccountPage(browser)
    # Attempt to login with known fake creds
    account.login('nonexistent@example.com', 'wrongpassword')
    err = account.get_error_message()
    assert err != '', 'Expected error message for failed login'

def test_cannot_checkout_empty_cart(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_shop()
    # Ensure cart empty by going to cart and removing items
    home.go_to_cart()
    cart = CartPage(browser)
    cart.remove_all_items()
    assert cart.is_cart_empty(), 'Cart must be empty for this negative test'
    # Attempt to proceed to checkout (if button present)
    # We simply assert that there's no checkout button when cart empty or appropriate message shown
    checkout_buttons = browser.find_elements_by_xpath("//a[contains(text(),'Proceed to Checkout')]")
    empty_msgs = browser.find_elements_by_css_selector('p.no-items, .cart-empty')
    assert checkout_buttons == [] or len(empty_msgs) > 0
