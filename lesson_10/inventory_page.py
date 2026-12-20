from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    """PageObject для страницы каталога товаров."""

    def __init__(self, driver) -> None:
        """
        Инициализация страницы каталога.

        :param driver: экземпляр WebDriver.
        :type driver: WebDriver
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self, item_id: str) -> None:
        """
        Добавляет товар в корзину по его идентификатору.

        :param item_id: ID кнопки добавления товара.
        :type item_id: str
        :return: None
        """
        self.driver.find_element(By.ID, item_id).click()

    def go_to_cart(self) -> None:
        """
        Переходит в корзину.

        :return: None
        """
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        self.wait.until(EC.url_contains("/cart.html"))
