from selenium.webdriver.common.by import By

class Locators:
    # Кнопки в хедере
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[contains(., 'Конструктор')]")
    ORDER_LIST_BUTTON = (By.XPATH, ".//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[contains(text(), 'Личный Кабинет')]")
    LOGO_BUTTON = (By.CSS_SELECTOR, ".AppHeader_header__logo__2D0X2")
    
    # Кнопки на главной
    ENTER_BUTTON_MAIN = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_BUTTON_BY_TEXT = (By.XPATH, "//button[contains(text(), 'Оформить')]")
    
    # Конструктор
    CONSTRUCTOR_BLOCK = (By.CSS_SELECTOR, ".BurgerIngredients_ingredients__menuContainer__Xu3Mo")
    CONSTRUCTOR_TITLE = (By.XPATH, ".//h1[text() = 'Соберите бургер']")
    
    # Ингредиенты
    FLUORESCENT_BUN = (By.XPATH, ".//p[text()='Флюоресцентная булка R2-D3']")
    FLUORESCENT_BUN_COUNTER = (By.XPATH, ".//p[text()='Флюоресцентная булка R2-D3']/ancestor::*[contains(@class, 'BurgerIngredient_ingredient')]//p[contains(@class, 'counter_counter__num')]")
    BURGER_BASKET = (By.XPATH, ".//ul[@class='BurgerConstructor_basket__list__l9dp_']")
    
    # Счетчики ингредиентов
    INGREDIENT_COUNTER = (By.XPATH, "//p[contains(@class, 'counter_counter__num')]")
    
    # Детали ингредиента
    INGREDIENT_DETAILS_TITLE = (By.XPATH, ".//h2[contains(text(), 'Детали ингредиента')]")
    INGREDIENT_DETAILS_EXIT_BUTTON = (By.XPATH, ".//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")
    
    # Лента заказов
    ORDERS_LIST_BLOCK = (By.CSS_SELECTOR, ".OrderFeed_list__OLh59")
    ALL_ORDERS_COUNTER = (By.XPATH, ".//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class,'OrderFeed_number')]")
    TODAY_ORDERS_COUNTER = (By.XPATH, ".//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class,'OrderFeed_number')]")
    FIRST_ORDER_IN_ORDER_LIST = (By.XPATH, ".//*[contains(@class, 'OrderHistory_link')]")
    INGREDIENTS_TEXT_IN_POPUP = (By.XPATH, ".//*[text()='Cостав']")
    
    # Заказы в работе
    ORDERS_IN_PROGRESS_SECTION = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul")
    ORDER_IN_PROGRESS_ITEM = (By.TAG_NAME, "li")
    NONE_ORDERS_IN_ORDERS_IN_PROGRESS = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderList__')]/li[text()='Все текущие заказы готовы!')]")
    ORDER_IN_PROGRESS = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li")

    # Форма входа
    EMAIL_INPUT = (By.XPATH, ".//input[@type='text' and @name='name']")
    PASSWORD_INPUT = (By.XPATH, ".//input[@type='password' and @name='Пароль']")
    ENTER_BUTTON = (By.XPATH, ".//button[contains(@class, 'button_button__33qZ0') and contains(text(), 'Войти')]")
    
    # Pop-up заказа
    ORDER_ID_IN_POPUP = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m')]")
    POPUP_CLOSE_BUTTON = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close')]")
    DEFAULT_ORDER_ID_IN_POPUP = "9999"
    
    # Личный кабинет
    EXIT_BUTTON_PERSONAL_ACCOUNT = (By.CLASS_NAME, "Account_button__14Yp3")
    ORDERS_HISTORY_BUTTON = (By.XPATH, ".//a[text()='История заказов']")
    ORDERS_HISTORY_LIST = (By.XPATH, ".//div[contains(@class, 'OrderHistory_orderHistory__qy1VB')]")
    
    # Восстановление пароля
    RECOVERY_BUTTON = (By.XPATH, "//button[contains(text(), 'Восстановить')]")
    SAVE_BUTTON = (By.XPATH, ".//button[text()='Сохранить']")
    SHOW_HIDE_PASSWORD_BUTTON = (By.XPATH, ".//div[contains(@class, 'input__icon-action')]")