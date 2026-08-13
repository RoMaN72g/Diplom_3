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



class OrderFeedPageLocators:
    # Гиперссылка "Лента Заказов"
    ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")


