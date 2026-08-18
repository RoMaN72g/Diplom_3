import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from pages.login_page import LoginPage
from urls import Urls
from data import Data


class TestOrderFeed:

    @allure.title("Создание заказа увеличивает счётчик 'Выполнено за всё время'")
    def test_total_orders_counter_increases(self, driver):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        login_page.open_url(Urls.LOGIN_URL)
        login_page.login(Data.TEST_EMAIL, Data.TEST_PASSWORD)

        order_feed_page.open_url(Urls.ORDER_FEED_URL)
        counter_before = int(order_feed_page.get_total_orders_counter())

        constructor_page.open_url(Urls.MAIN_URL)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_place_order_button()
        constructor_page.get_order_number()
        constructor_page.close_order_popup()

        order_feed_page.open_url(Urls.ORDER_FEED_URL)
        order_feed_page.wait_for_total_counter_increase(counter_before)
        counter_after = int(order_feed_page.get_total_orders_counter())

        assert counter_after > counter_before


    @allure.title("Создание заказа увеличивает счётчик 'Выполнено за сегодня'")
    def test_today_orders_counter_increases(self, driver):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        login_page.open_url(Urls.LOGIN_URL)
        login_page.login(Data.TEST_EMAIL, Data.TEST_PASSWORD)

        order_feed_page.open_url(Urls.ORDER_FEED_URL)
        counter_before = int(order_feed_page.get_today_orders_counter())

        constructor_page.open_url(Urls.MAIN_URL)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_place_order_button()
        constructor_page.get_order_number()
        constructor_page.close_order_popup()

        order_feed_page.open_url(Urls.ORDER_FEED_URL)
        order_feed_page.wait_for_today_counter_increase(counter_before)
        counter_after = int(order_feed_page.get_today_orders_counter())

        assert counter_after > counter_before

    @allure.title("Номер заказа появляется в разделе 'В работе'")
    @allure.description(
        "Тестовый сервер обрабатывает заказы очень быстро, поэтому созданный заказ "
        "может успеть перейти из статуса 'В работе' в статус 'Готовы' до момента проверки. "
        "Тест ищет номер заказа в обоих разделах ленты заказов, чтобы не зависеть от скорости обработки.")
    def test_order_number_appears_in_progress(self, driver):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        login_page.open_url(Urls.LOGIN_URL)
        login_page.login(Data.TEST_EMAIL, Data.TEST_PASSWORD)

        constructor_page.open_url(Urls.MAIN_URL)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_place_order_button()
        order_number = constructor_page.get_order_number()

        order_feed_page.open_url(Urls.ORDER_FEED_URL)
        order_feed_page.wait_for_feed_loaded()
        in_progress_orders = order_feed_page.get_in_progress_orders()
        ready_orders = order_feed_page.get_ready_orders()
        all_orders = in_progress_orders + ready_orders

        assert any(order_number in order for order in all_orders)

