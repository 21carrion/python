from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """PageObject для страницы медленного калькулятора."""

    def __init__(self, driver) -> None:
        """
        Инициализация страницы калькулятора.

        :param driver: экземпляр WebDriver.
        :type driver: WebDriver
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 46)

    def open(self) -> None:
        """
        Открывает страницу медленного калькулятора.

        :return: None
        """
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def set_delay(self, delay_value: str) -> None:
        """
        Устанавливает задержку вычисления.

        :param delay_value: значение задержки в секундах.
        :type delay_value: str
        :return: None
        """
        delay_input = self.driver.find_element(By.ID, "delay")
        delay_input.clear()
        delay_input.send_keys(str(delay_value))

    def click_button(self, button_text: str) -> None:
        """
        Нажимает на кнопку калькулятора по её тексту.

        :param button_text: текст кнопки.
        :type button_text: str
        :return: None
        """
        button = self.driver.find_element(
            By.XPATH, f"//span[text()='{button_text}']"
        )
        button.click()

    def get_result(self) -> None:
        """
        Ожидает появления результата вычисления на экране.

        :return: None
        """
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CLASS_NAME, "screen"), "15"
            )
        )

    def get_screen_text(self) -> str:
        """
        Возвращает текст, отображаемый на экране калькулятора.

        :return: текст экрана калькулятора.
        :rtype: str
        """
        return self.driver.find_element(By.CLASS_NAME, "screen").text
