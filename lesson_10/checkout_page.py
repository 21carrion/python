from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """PageObject для страницы оформления заказа."""

    def __init__(self, driver) -> None:
        """
        Инициализация страницы оформления.

        :param driver: экземпляр WebDriver.
        :type driver: WebDriver
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_form(
        self, first_name: str, last_name: str, zip_code: str
    ) -> None:
        """
        Заполняет форму данными покупателя и переходит далее.

        :param first_name: имя.
        :type first_name: str
        :param last_name: фамилия.
        :type last_name: str
        :param zip_code: почтовый индекс.
        :type zip_code: str
        :return: None
        """
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(zip_code)
        self.driver.find_element(By.ID, "continue").click()
        self.wait.until(EC.url_contains("/checkout-step-two.html"))

    def get_total(self) -> str:
        """
        Возвращает итоговую сумму заказа.

        :return: текст итоговой суммы.
        :rtype: str
        """
        total_elem = self.wait.until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        )
        return total_elem.text
