from pages.base_page import BasePage
from locators import ConstructorPageLocators, OrderFeedPageLocators


class ConstructorPage(BasePage):

    def open_constructor(self):
        self.click(ConstructorPageLocators.CONSTRUCTOR_LINK)

    def click_ingredient(self):
        self.click(ConstructorPageLocators.BURGER_INGREDIENT_LINK)

    def close_ingredient_popup(self):
        self.click(ConstructorPageLocators.MODAL_CLOSE_BUTTON)

    def get_ingredient_counter(self):
        return self.get_text(ConstructorPageLocators.BURGER_INGREDIENT_COUNTER)
