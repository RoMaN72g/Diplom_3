from selenium.webdriver.common.by import By

class ConstructorPageLocators:
    # Гиперссылка "Конструктор".
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    # Ингредиент для бургера.
    BURGER_INGREDIENT_LINK = (By.XPATH, "//p[contains(@class, 'BurgerIngredient')][text()='Краторная булка N-200i']")
    # Детали ингредиента.
    INGREDIENT_DETAILS_NAME = (By.XPATH,"//p[contains(@class, 'text_type_main-medium')][text()='Краторная булка N-200i']")
    # Кнопка закрытия попапа с деталями ингредиента (крестик), привязана к контейнеру попапа
    MODAL_CLOSE_BUTTON = (By.XPATH, "//h2[text()='Детали ингредиента']/ancestor::section//button")
    # Счетчик ингредиентов.
    BURGER_INGREDIENT_COUNTER = (By.XPATH,"//p[contains(@class, 'BurgerIngredient')][text()='Краторная булка N-200i']/ancestor::a//p[contains(@class, 'counter__num')]")
    # Зона добавления ингредиента (конструктор бургера)
    CONSTRUCTOR_DROP_ZONE = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")
    # Кнопка "Оформить заказ"
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    # Идентификатор заказа (номер в попапе после оформления)
    ORDER_NUMBER_POPUP = (By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]")
    # Кнопка закрытия попапа с номером заказа
    ORDER_POPUP_CLOSE_BUTTON = (By.XPATH, "//p[text()='идентификатор заказа']/ancestor::section//button")

class OrderFeedPageLocators:
    # Гиперссылка "Лента Заказов"
    ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
    # Список номеров заказов в разделе "В работе"
    ORDER_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li")
    # Счётчик "Выполнено за всё время"
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    # Счётчик "Выполнено за сегодня"
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    # Список номеров заказов в разделе "Готовы:"
    ORDER_READY_LIST = (By.XPATH, "//ul[@class='OrderFeed_orderList__cBvyi']//li")


class LoginPageLocators:
    # Поле ввода 'Email'.
    INPUT_EMAIL_ACC = (By.CSS_SELECTOR, "input[name='name']")
    # Поле ввода 'Пароль'.
    INPUT_PASS_ACC = (By.CSS_SELECTOR, "input[name='Пароль']")
    # Кнопка 'Войти'.
    ENTER_ACC_BTN = (By.XPATH, "//button[text()='Войти']")




