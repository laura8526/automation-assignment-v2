import uuid
from pages.home_page import HomePage
from pages.account_page import AccountPage
from pages.address_page import AddressPage

def test_add_billing_address(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_my_account()
    account = AccountPage(browser)
    email = f"profile+{uuid.uuid4().hex[:6]}@example.com"
    pwd = 'P@ssword123!'
    account.register(email, pwd)
    assert account.is_logged_in()
    addr = AddressPage(browser)
    addr.go_to_addresses()
    addr.add_billing_address(first='Annapurna', last='Mitra', street='MG Road 10', city='Kolkata', postcode='700001', phone='9876543210', email=email)
    billing_text = addr.get_billing_address_text()
    assert 'Annapurna' in billing_text or 'Mitra' in billing_text, 'Billing address should contain the saved name'
