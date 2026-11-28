from selenium import webdriver
from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


def test_shop_total():
    driver = webdriver.Firefox()

    try:
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(driver)
        inventory_page.add_to_cart("add-to-cart-sauce-labs-backpack")
        inventory_page.add_to_cart("add-to-cart-sauce-labs-bolt-t-shirt")
        inventory_page.add_to_cart("add-to-cart-sauce-labs-onesie")
        inventory_page.go_to_cart()

        cart_page = CartPage(driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Иван", "Петров", "123456")

        total_text = checkout_page.get_total()

        assert total_text == "Total: $58.29"
    finally:
        driver.quit()
