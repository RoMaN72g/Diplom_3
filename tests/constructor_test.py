import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from urls import Urls


class TestConstructor:

    @allure.title("Клик на 'Конструктор' открывает страницу конструктора")
    def test_constructor_link(self, driver):
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        constructor_page.open_url(Urls.MAIN_URL)
        order_feed_page.open_order_feed()
        constructor_page.open_constructor()

        assert driver.current_url == Urls.MAIN_URL

    @allure.title("Клик на 'Лента заказов' открывает страницу ленты заказов")
    def test_order_feed_link(self, driver):
        order_feed_page = OrderFeedPage(driver)
        constructor_page = ConstructorPage(driver)

        constructor_page.open_url(Urls.MAIN_URL)
        order_feed_page.open_order_feed()

        assert driver.current_url == Urls.ORDER_FEED_URL
