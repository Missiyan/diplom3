from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[.//p[contains(normalize-space(), 'Личный Кабинет')]]")
    TEXT_COLLECT_BURGER = (By.XPATH, ".//*[text()='Соберите бургер']")
    TEXT_ORDER_FEED = (By.XPATH, ".//*[text()='Лента заказов']")
    BURGER_INGREDIENT = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[{index}]")
    INGREDIENT_COUNTER = (By.XPATH, "(.//p[@class='counter_counter__num__3nue1'])[{index}]")
    TEXT_INGREDIENT_DETAILS = (By.XPATH, ".//*[text()='Детали ингредиента']")
    BUTTON_CLOSE_INGREDIENT_DETAILS = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close_modified')]")
    MODAL_OVERLAY = (By.XPATH,"//div[contains(@class, 'Modal_modal_overlay')]")
    DROP_ZONE_CONSTRUCTOR = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_bottom')]")

    BUTTON_PLACE_ORDER = (By.XPATH, ".//button[text()='Оформить заказ']")
    TEXT_ORDER_ID = (By.XPATH, ".//p[text()='идентификатор заказа']")

    TEXT_IN_ORDER_ID = (
        By.XPATH,
        ".//*[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']",
    )

    BUTTON_CLOSE_ORDER_ID = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close')]")