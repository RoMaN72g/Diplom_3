import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу по URL: {url}")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Дождаться появления элемента: {locator}")
    def wait_for_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator):
        self.wait_for_element(locator).click()

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator):
        return self.wait_for_element(locator).text

    @allure.step("Прокрутить страницу до элемента: {locator}")
    def scroll_to_element(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step("Перетащить ингредиент в зону конструктора: {source_locator}")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def send_keys(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)
