import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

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
        self.wait.until(EC.element_to_be_clickable(locator)).click()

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
        js_script = """
        function fireEvent(element, type, dataTransfer) {
            const rect = element.getBoundingClientRect();
            const event = new Event(type, {bubbles: true, cancelable: true});
            event.dataTransfer = dataTransfer;
            event.clientX = rect.x + rect.width / 2;
            event.clientY = rect.y + rect.height / 2;
            element.dispatchEvent(event);
        }
        const dataTransfer = new DataTransfer();
        fireEvent(arguments[0], 'dragstart', dataTransfer);
        fireEvent(arguments[1], 'dragenter', dataTransfer);
        fireEvent(arguments[1], 'dragover', dataTransfer);
        fireEvent(arguments[1], 'drop', dataTransfer);
        fireEvent(arguments[0], 'dragend', dataTransfer);
        """
        self.driver.execute_script(js_script, source, target)

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def send_keys(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Дождаться исчезновения элемента: {locator}")
    def wait_for_element_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Дождаться изменения текста элемента: {locator}")
    def wait_for_text_change(self, locator, old_text):
        self.wait.until(lambda driver: self.driver.find_element(*locator).text != old_text)

    @allure.step("Получить текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url


    @allure.step("Проверить видимость элемента: {locator}")
    def check_element_visibility(self, locator):
        return self.find_element(locator).is_displayed()






