import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.main_page import MainPage
import allure

class TestHeaderNavigation:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.page = MainPage(driver)
        self.wait = WebDriverWait(driver, 15)
        with allure.step("Открыть главную страницу"):
            self.page.open_main()

    @allure.feature("Навигация")
    @allure.story("Переход по логотипу Яндекса")
    @allure.title("Клик по логотипу Яндекса открывает dzen.ru")
    def test_click_yandex_logo_opens_yandex(self):
        with allure.step("Кликнуть по логотипу Яндекса"):
            self.page.click_element(self.page.LOGO_YANDEX)

        with allure.step("Дождаться появления второй вкладки и переключиться на неё"):
            self.wait.until(lambda d: len(d.window_handles) > 1)
            self.driver.switch_to.window(self.driver.window_handles[-1])

        with allure.step("Проверить, что URL содержит dzen.ru"):
            self.wait.until(lambda d: "dzen.ru" in d.current_url)
            assert "dzen.ru" in self.driver.current_url, "Логотип Яндекса не ведёт на dzen.ru"

    @allure.feature("Навигация")
    @allure.story("Переход по логотипу Самоката")
    @allure.title("Клик по логотипу Самоката возвращает на главную")
    def test_click_scooter_logo_returns_to_main(self):
        with allure.step("Кликнуть по верхней кнопке «Заказать», чтобы уйти с главной"):
            self.page.click_element(self.page.ORDER_BUTTON_TOP)

        with allure.step("Кликнуть по логотипу Самоката, чтобы вернуться на главную"):
            self.page.click_element(self.page.LOGO_SCOOTER)

        with allure.step("Дождаться возвращения на главную страницу"):
            self.wait.until(lambda d: self.page.BASE_URL in d.current_url)
            assert self.driver.current_url.endswith("/"), "Логотип Самоката не возвращает на главную"
