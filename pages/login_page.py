import allure
from pages.base_page import BasePage
from locators import LoginPageLocators, ConstructorPageLocators
from selenium.webdriver.common.by import By



class LoginPage(BasePage):

    @allure.step("Ввести email для входа")
    def enter_email(self, email):
        self.send_keys(LoginPageLocators.INPUT_EMAIL_ACC, email)

    @allure.step("Ввести пароль для входа")
    def enter_password(self, password):
        self.send_keys(LoginPageLocators.INPUT_PASS_ACC, password)

    @allure.step("Нажать кнопку 'Войти'")
    def click_login_button(self):
        self.click(LoginPageLocators.ENTER_ACC_BTN)

    @allure.step("Залогиниться под пользователем: {email}")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
        self.wait_for_element(ConstructorPageLocators.PLACE_ORDER_BUTTON)
