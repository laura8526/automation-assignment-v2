from pages.home_page import HomePage
from pages.shop_page import ShopPage
from pages.cart_page import CartPage

def test_add_and_remove_product_from_cart(browser, base_url):
    home = HomePage(browser)
    home.load(base_url)
    home.go_to_shop()
    shop = ShopPage(browser)
    shop.add_first_product_to_cart()
    # go to cart and assert item present
    home.go_to_cart()
    cart = CartPage(browser)
    items = cart.get_cart_items()
    assert len(items) > 0, 'Expected at least one item in cart after adding'
    # check remove
    cart.remove_all_items()
    assert cart.is_cart_empty(), 'Cart should be empty after removing items'
