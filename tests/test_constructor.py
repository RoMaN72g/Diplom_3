import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from urls import Urls
from locators import ConstructorPageLocators


class TestConstructor:

    @allure.title("Клик на 'Конструктор' открывает страницу конструктора")
    def test_constructor_link(self, driver):
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        constructor_page.open_url(Urls.MAIN_URL)
        order_feed_page.open_order_feed()
        constructor_page.open_constructor()

        assert constructor_page.get_current_url() == Urls.MAIN_URL

    @allure.title("Клик на 'Лента заказов' открывает страницу ленты заказов")
    def test_order_feed_link(self, driver):
        order_feed_page = OrderFeedPage(driver)
        constructor_page = ConstructorPage(driver)

        constructor_page.open_url(Urls.MAIN_URL)
        order_feed_page.open_order_feed()

        assert constructor_page.get_current_url() == Urls.ORDER_FEED_URL

    @allure.title("Клик по ингредиенту открывает попап с деталями")
    def test_ingredient_popup_opens(self, driver):
        page = ConstructorPage(driver)
        page.open_url(Urls.MAIN_URL)
        page.click_ingredient()

        assert page.check_element_visibility(ConstructorPageLocators.INGREDIENT_DETAILS_NAME)

    @allure.title("Попап с деталями ингредиента закрывается по крестику")
    def test_ingredient_popup_closes(self, driver):
        page = ConstructorPage(driver)
        page.open_url(Urls.MAIN_URL)
        page.click_ingredient()
        page.close_ingredient_popup()

        assert page.wait_for_element_invisible(ConstructorPageLocators.INGREDIENT_DETAILS_NAME)

    @allure.title("Добавление ингредиента увеличивает его счётчик")
    def test_ingredient_counter_increases(self, driver):
        page = ConstructorPage(driver)
        page.open_url(Urls.MAIN_URL)
        counter_before = page.get_ingredient_counter()
        page.drag_ingredient_to_constructor()
        counter_after = page.get_ingredient_counter()

        assert int(counter_before) == 0
        assert int(counter_after) == 2




