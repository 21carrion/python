import allure
from selenium import webdriver
from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


@allure.title("Проверка итоговой стоимости заказа в магазине")
@allure.description("Оформление заказа на 3 товара и проверка итоговой суммы.")
@allure.feature("Магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop_total():
    driver = webdriver.Firefox()

    try:
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        with allure.step("Авторизация под standard_user"):
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавление трёх товаров в корзину"):
            inventory_page.add_to_cart("add-to-cart-sauce-labs-backpack")
            inventory_page.add_to_cart("add-to-cart-sauce-labs-bolt-t-shirt")
            inventory_page.add_to_cart("add-to-cart-sauce-labs-onesie")
            inventory_page.go_to_cart()

        with allure.step("Переход к оформлению заказа"):
            cart_page.checkout()

        with allure.step("Заполнение формы оформления заказа"):
            checkout_page.fill_form("Wbah", "Netpos", "123456")

        with allure.step("Проверка итоговой суммы"):
            total_text = checkout_page.get_total()
            assert total_text == "Total: $58.29"
    finally:
        driver.quit()
