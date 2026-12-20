import allure
from selenium import webdriver
from calculator_page import CalculatorPage


@allure.title("Проверка работы медленного калькулятора")
@allure.description(
    "Тест проверяет вычисление 7 + 8 = 15 "
    "с задержкой 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_calculator():
    driver = webdriver.Chrome()

    try:
        page = CalculatorPage(driver)

        with allure.step("Открытие страницы калькулятора"):
            page.open()

        with allure.step("Установка задержки 45 секунд"):
            page.set_delay("45")

        with allure.step("Ввод выражения 7 + 8 ="):
            page.click_button("7")
            page.click_button("+")
            page.click_button("8")
            page.click_button("=")

        with allure.step("Ожидание результата"):
            page.get_result()

        with allure.step("Проверка результата на экране"):
            assert page.get_screen_text() == "15"
    finally:
        driver.quit()
