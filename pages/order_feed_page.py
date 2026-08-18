from pages.base_page import BasePage
from locators import OrderFeedPageLocators
import allure
from selenium.webdriver.common.by import By


class OrderFeedPage(BasePage):

    @allure.step("Открыть страницу ленты заказов")
    def open_order_feed(self):
        self.click(OrderFeedPageLocators.ORDER_FEED_LINK)

    @allure.step("Получить счётчик 'Выполнено за всё время'")
    def get_total_orders_counter(self):
        return self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER)

    @allure.step("Получить счётчик 'Выполнено за сегодня'")
    def get_today_orders_counter(self):
        return self.get_text(OrderFeedPageLocators.TODAY_ORDERS_COUNTER)

    @allure.step("Получить список номеров заказов 'В работе'")
    def get_in_progress_orders(self):
        elements = self.driver.find_elements(*OrderFeedPageLocators.ORDER_IN_PROGRESS_LIST)
        return [element.text for element in elements]

    @allure.step("Получить список номеров заказов 'Готовы'")
    def get_ready_orders(self):
        elements = self.driver.find_elements(*OrderFeedPageLocators.ORDER_READY_LIST)
        return [element.text for element in elements]

    @allure.step("Дождаться загрузки ленты заказов")
    def wait_for_feed_loaded(self):
        self.wait_for_element(OrderFeedPageLocators.ORDER_IN_PROGRESS_LIST)

    @allure.step("Дождаться увеличения счётчика 'Выполнено за всё время'")
    def wait_for_total_counter_increase(self, counter_before):
        self.wait.until(lambda driver: int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER)) > counter_before)

    @allure.step("Дождаться увеличения счётчика 'Выполнено за сегодня'")
    def wait_for_today_counter_increase(self, counter_before):
        self.wait.until(lambda driver: int(self.get_text(OrderFeedPageLocators.TODAY_ORDERS_COUNTER)) > counter_before)




