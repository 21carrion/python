from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """PageObject для страницы корзины."""

    def __init__(self, driver) -> None:
        """
        Инициализация страницы корзины.

        :param driver: экземпляр WebDriver.
        :type driver: WebDriver
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def checkout(self) -> None:
        """
        Нажимает кнопку оформления заказа и ждёт перехода.

        :return: None
        """
        self.driver.find_element(By.ID, "checkout").click()
        self.wait.until(EC.url_contains("/checkout-step-one.html"))
