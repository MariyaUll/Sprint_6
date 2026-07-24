from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Ждёт и возвращает видимый элемент по локатору."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):

        el = self.find_element(locator)
        # Скроллим, чтобы элемент был в области видимости
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'center'});",
            el
        )
        clickable_el = self.wait.until(EC.element_to_be_clickable(el))
        clickable_el.click()

    def get_text(self, locator):
        """Возвращает текст элемента."""
        return self.find_element(locator).text.strip()

    def is_visible(self, locator):
        """Проверяет видимость элемента (возвращает True/False)."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator), timeout=3)
            return True
        except Exception:
            return False

    def open(self, url):
        self.driver.get(url)
