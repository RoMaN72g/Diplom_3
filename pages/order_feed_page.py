from pages.base_page import BasePage
from locators import OrderFeedPageLocators
import allure


class OrderFeedPage(BasePage):

    @allure.step("Открыть страницу ленты заказов")
    def open_order_feed(self):
        self.click(OrderFeedPageLocators.ORDER_FEED_LINK)
