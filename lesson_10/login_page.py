from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """PageObject для страницы авторизации saucedemo."""

    def __init__(self, driver) -> None:
        """
        Инициализация страницы авторизации.

        :param driver: экземпляр WebDriver.
        :type driver: WebDriver
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self) -> None:
        """
        Открывает главную страницу saucedemo.

        :return: None
        """
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """
        Выполняет вход в систему.

        :param username: имя пользователя.
        :type username: str
        :param password: пароль.
        :type password: str
        :return: None
        """
        user_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "user-name"))
        )
        user_field.send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
        self.wait.until(EC.url_contains("/inventory.html"))
