from pages.base_page import BasePage
from locators import ConstructorPageLocators, OrderFeedPageLocators
import allure
from selenium.webdriver.common.by import By



class ConstructorPage(BasePage):

    @allure.step("Открыть страницу конструктора")
    def open_constructor(self):
        self.click(ConstructorPageLocators.CONSTRUCTOR_LINK)

    @allure.step("Кликнуть по ингредиенту")
    def click_ingredient(self):
        self.click(ConstructorPageLocators.BURGER_INGREDIENT_LINK)

    @allure.step("Закрыть попап с деталями ингредиента")
    def close_ingredient_popup(self):
        self.click(ConstructorPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_counter(self):
        return self.get_text(ConstructorPageLocators.BURGER_INGREDIENT_COUNTER)

    @allure.step("Перетащить ингредиент в зону конструктора")
    def drag_ingredient_to_constructor(self):
        self.drag_and_drop(ConstructorPageLocators.BURGER_INGREDIENT_LINK, ConstructorPageLocators.CONSTRUCTOR_DROP_ZONE)

    @allure.step("Нажать 'Оформить заказ'")
    def click_place_order_button(self):
        element = self.wait_for_element(ConstructorPageLocators.PLACE_ORDER_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Закрыть попап с номером заказа")
    def close_order_popup(self):
        element = self.wait_for_element(ConstructorPageLocators.ORDER_POPUP_CLOSE_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить номер заказа из попапа")
    def get_order_number(self):
        self.wait_for_text_change(ConstructorPageLocators.ORDER_NUMBER_POPUP, "9999")
        return self.get_text(ConstructorPageLocators.ORDER_NUMBER_POPUP)






