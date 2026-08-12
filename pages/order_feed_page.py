from pages.base_page import BasePage
from locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):

    def open_order_feed(self):
        self.click(OrderFeedPageLocators.ORDER_FEED_LINK)
