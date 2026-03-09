import allure
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class ConstructorPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.browser_name = getattr(driver, 'browser_name', 'chrome')
        self.logger.info(f"Инициализация ConstructorPage для браузера: {self.browser_name}")
    
    @allure.step("Кликнуть на 'Конструктор' в шапке")
    def click_constructor(self):
        self.logger.info("Клик на Конструктор")
        self.click_element(Locators.CONSTRUCTOR_BUTTON)
        self.wait_for_element(Locators.CONSTRUCTOR_TITLE)
    
    @allure.step("Кликнуть на 'Лента заказов' в шапке")
    def click_order_feed(self):
        self.logger.info("Клик на Ленту заказов")
        self.click_element(Locators.ORDER_LIST_BUTTON)
        self.wait_for_element(Locators.ORDERS_LIST_BLOCK)
    
    @allure.step("Кликнуть на логотип")
    def click_logo(self):
        self.logger.info("Клик на логотип")
        self.click_element(Locators.LOGO_BUTTON)
    
    @allure.step("Кликнуть на ингредиент 'Флюоресцентная булка'")
    def click_fluorescent_bun(self):
        self.logger.info("Клик на ингредиент Флюоресцентная булка")
        self.click_element(Locators.FLUORESCENT_BUN)
        self.wait_for_element(Locators.INGREDIENT_DETAILS_TITLE)
    
    @allure.step("Проверить видимость окна с деталями ингредиента")
    def is_ingredient_details_visible(self):
        result = self.is_element_visible(Locators.INGREDIENT_DETAILS_TITLE, timeout=5)
        self.logger.debug(f"Окно деталей ингредиента видимо: {result}")
        return result
    
    @allure.step("Закрыть окно с деталями ингредиента")
    def close_ingredient_details(self):
        self.logger.info("Закрытие окна с деталями ингредиента")
        self.click_element(Locators.INGREDIENT_DETAILS_EXIT_BUTTON)
        self.wait_for_element_to_disappear(Locators.INGREDIENT_DETAILS_TITLE)
    
    @allure.step("Проверить, что окно с деталями закрыто")
    def is_ingredient_details_closed(self):
        result = self.is_element_invisible(Locators.INGREDIENT_DETAILS_TITLE, timeout=5)
        self.logger.debug(f"Окно деталей ингредиента закрыто: {result}")
        return result
    
    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self):
        self.logger.info(f"Добавление ингредиента в заказ для {self.browser_name}")
        
        old_count = self.get_ingredient_counter()
        self.logger.debug(f"Начальный счетчик: {old_count}")
        
        success = self._try_drag_and_drop()
        
        if success:
            try:
                self.wait_for_condition(
                    lambda driver: self.get_ingredient_counter() > old_count,
                    timeout=10,
                    message="Счетчик не увеличился"
                )
                new_count = self.get_ingredient_counter()
                self.logger.info(f"Ингредиент добавлен успешно. Счетчик: {old_count} -> {new_count}")
                return True
            except TimeoutException:
                self.logger.error("Счетчик не увеличился в течение 10 секунд")
                return False
        
        self.logger.error("Не удалось добавить ингредиент")
        return False
    
    def _try_drag_and_drop(self):
        try:
            if self.browser_name == 'firefox':
                self.logger.debug("Firefox: пробуем несколько методов")
                
                try:
                    self.logger.debug("Метод 1: DragEvent")
                    success = self.drag_and_drop_with_events(
                        Locators.FLUORESCENT_BUN, 
                        Locators.BURGER_BASKET
                    )
                    if success:
                        try:
                            self.wait_for_condition(
                                lambda d: self.get_ingredient_counter() > 0,
                                timeout=3,
                                message="Счетчик не увеличился после DragEvent"
                            )
                            self.logger.info("DragEvent сработал успешно")
                            return True
                        except TimeoutException:
                            self.logger.debug("DragEvent не увеличил счетчик")
                except Exception as e:
                    self.logger.debug(f"DragEvent не сработал: {e}")
                
                try:
                    self.logger.debug("Метод 2: Старый JS drag and drop")
                    ingredient = self.find_element(Locators.FLUORESCENT_BUN)
                    basket = self.find_element(Locators.BURGER_BASKET)
                    success = self.drag_and_drop_js(ingredient, basket)
                    if success:
                        try:
                            self.wait_for_condition(
                                lambda d: self.get_ingredient_counter() > 0,
                                timeout=3,
                                message="Счетчик не увеличился после старого JS"
                            )
                            self.logger.info("Старый JS сработал успешно")
                            return True
                        except TimeoutException:
                            self.logger.debug("Старый JS не увеличил счетчик")
                except Exception as e:
                    self.logger.debug(f"Старый JS не сработал: {e}")
                
                try:
                    self.logger.debug("Метод 3: Двойной клик")
                    ingredient = self.find_element(Locators.FLUORESCENT_BUN)
                    actions = ActionChains(self.driver)
                    actions.double_click(ingredient).perform()
                    try:
                        self.wait_for_condition(
                            lambda d: self.get_ingredient_counter() > 0,
                            timeout=3,
                            message="Счетчик не увеличился после двойного клика"
                        )
                        self.logger.info("Двойной клик сработал успешно")
                        return True
                    except TimeoutException:
                        self.logger.debug("Двойной клик не увеличил счетчик")
                except Exception as e:
                    self.logger.debug(f"Двойной клик не сработал: {e}")
                
                try:
                    self.logger.debug("Метод 4: Простой клик")
                    ingredient = self.find_element(Locators.FLUORESCENT_BUN)
                    ingredient.click()
                    try:
                        self.wait_for_condition(
                            lambda d: self.get_ingredient_counter() > 0,
                            timeout=3,
                            message="Счетчик не увеличился после простого клика"
                        )
                        self.logger.info("Простой клик сработал успешно")
                        return True
                    except TimeoutException:
                        self.logger.debug("Простой клик не увеличил счетчик")
                except Exception as e:
                    self.logger.debug(f"Простой клик не сработал: {e}")
                
                self.logger.error("Все методы Firefox не сработали")
                return False
                
            else:
                self.logger.debug("Chrome: используем ActionChains")
                ingredient = self.find_element(Locators.FLUORESCENT_BUN)
                basket = self.find_element(Locators.BURGER_BASKET)
                actions = ActionChains(self.driver)
                actions.drag_and_drop(ingredient, basket).perform()
                
                try:
                    self.wait_for_condition(
                        lambda d: self.get_ingredient_counter() > 0,
                        timeout=5,
                        message="Счетчик не увеличился после drag and drop в Chrome"
                    )
                    return True
                except TimeoutException:
                    self.logger.error("Счетчик не увеличился после drag and drop в Chrome")
                    return False
                
        except Exception as e:
            self.logger.error(f"Ошибка при перетаскивании: {e}")
            return False
    
    @allure.step("Получить счетчик ингредиента")
    def get_ingredient_counter(self):
        try:
            counters = self.find_elements(Locators.INGREDIENT_COUNTER, timeout=3)
            
            for counter in counters:
                text = counter.text.strip()
                if text and text.isdigit():
                    return int(text)
            
            try:
                bun_counter = self.find_element(Locators.FLUORESCENT_BUN_COUNTER, timeout=2)
                text = bun_counter.text.strip()
                if text and text.isdigit():
                    return int(text)
            except:
                pass
            
            return 0
        except TimeoutException:
            self.logger.debug("Счетчики не найдены")
            return 0
        except Exception as e:
            self.logger.error(f"Ошибка при получении счетчика: {e}")
            return 0
    
    @allure.step("Залогиниться")
    def login(self, email, password):
        self.logger.info(f"Вход в систему для {self.browser_name}")
        try:
            self.click_element(Locators.ENTER_BUTTON_MAIN)
            self.wait_for_element(Locators.EMAIL_INPUT)
            
            self.send_keys(Locators.EMAIL_INPUT, email)
            self.send_keys(Locators.PASSWORD_INPUT, password)
            self.click_element(Locators.ENTER_BUTTON)
            
            self.wait_for_element(Locators.MAKE_ORDER_BUTTON)
            self.logger.info("Успешный вход в систему")
            return True
        except Exception as e:
            self.logger.error(f"Ошибка при входе: {e}")
            return False
    
    @allure.step("Попытаться оформить заказ без авторизации")
    def try_to_order_without_login(self):
        self.logger.info("Попытка оформить заказ без авторизации")
        if self.is_element_visible(Locators.MAKE_ORDER_BUTTON, timeout=3):
            self.logger.info("Кнопка оформления заказа найдена, кликаем")
            self.click_js(Locators.MAKE_ORDER_BUTTON)
            return True
        self.logger.info("Кнопка оформления заказа не найдена")
        return False
    
    @allure.step("Создать заказ")
    def create_order(self):
        self.logger.info("Создание заказа")
        try:
            if not self.add_ingredient_to_order():
                self.logger.error("Не удалось добавить ингредиент")
                return False
            
            self.logger.debug("Ингредиент добавлен, нажимаем кнопку оформления заказа")
            self.click_element(Locators.MAKE_ORDER_BUTTON)
            
            try:
                self.wait_for_element(Locators.ORDER_ID_IN_POPUP, timeout=20)
                self.logger.info("Окно заказа появилось")
                
                order_number = self.get_order_number()
                if order_number == '9999' or not order_number:
                    self.logger.warning(f"Получен некорректный номер заказа: {order_number}")
                
                return True
            except TimeoutException:
                self.logger.error("Окно заказа не появилось в течение 20 секунд")
                return False
                
        except Exception as e:
            self.logger.error(f"Ошибка при создании заказа: {e}")
            return False
    
    @allure.step("Получить номер заказа")
    def get_order_number(self):
        self.logger.info("Получение номера заказа")
        
        def is_real_order_number(driver):
            try:
                order_element = self.find_element(Locators.ORDER_ID_IN_POPUP)
                order_text = order_element.text.strip('#')
                return order_text if order_text and order_text != '9999' else False
            except:
                return False
        
        try:
            real_order_number = self.wait_for_condition(
                is_real_order_number,
                timeout=20,
                message="Ожидание реального номера заказа"
            )
            self.logger.info(f"Получен номер заказа: {real_order_number}")
            return real_order_number
        except TimeoutException:
            self.logger.warning("Реальный номер заказа не получен, пробуем получить текущий")
            try:
                order_number = self.get_text(Locators.ORDER_ID_IN_POPUP).strip('#')
                self.logger.info(f"Получен номер заказа: {order_number}")
                return order_number
            except Exception as e:
                self.logger.error(f"Не удалось получить номер заказа: {e}")
                return "0"
    
    @allure.step("Закрыть окно подтверждения заказа")
    def close_order_confirmation(self):
        self.logger.info("Закрытие окна подтверждения заказа")
        try:
            self.click_element(Locators.POPUP_CLOSE_BUTTON)
            self.wait_for_element_to_disappear(Locators.ORDER_ID_IN_POPUP, timeout=10)
            self.logger.debug("Окно подтверждения закрыто")
            return True
        except TimeoutException:
            self.logger.warning("Не удалось закрыть окно подтверждения за 10 секунд")
            return False
    
    @allure.step("Проверить, что мы на главной")
    def is_on_main_page(self):
        result = self.is_element_visible(Locators.CONSTRUCTOR_TITLE, timeout=5)
        self.logger.debug(f"На главной странице: {result}")
        return result
    
    @allure.step("Проверить, что окно заказа не появилось")
    def is_order_window_invisible(self, timeout=3):
        result = self.is_element_invisible(Locators.ORDER_ID_IN_POPUP, timeout=timeout)
        self.logger.debug(f"Окно заказа невидимо: {result}")
        return result
    
    @allure.step("Проверить, что форма входа видима")
    def is_login_form_visible(self, timeout=2):
        result = self.is_element_visible(Locators.EMAIL_INPUT, timeout=timeout)
        self.logger.debug(f"Форма входа видима: {result}")
        return result
    
    @allure.step("Проверить наличие кнопки оформления заказа")
    def is_order_button_visible(self):
        result = self.is_element_visible(Locators.MAKE_ORDER_BUTTON, timeout=5)
        self.logger.debug(f"Кнопка оформления заказа видима: {result}")
        return result
    
    @allure.step("Проверить видимость ингредиента")
    def is_ingredient_visible(self):
        result = self.is_element_visible(Locators.FLUORESCENT_BUN, timeout=5)
        self.logger.debug(f"Ингредиент видим: {result}")
        return result
    
    @allure.step("Дождаться загрузки страницы")
    def wait_for_page_load(self):
        self.logger.info("Ожидание загрузки страницы")
        return self.wait_for_element(Locators.MAKE_ORDER_BUTTON)
    
    @allure.step("Проверить, что пользователь авторизован")
    def is_user_authenticated(self):
        result = self.is_element_visible(Locators.MAKE_ORDER_BUTTON, timeout=5)
        self.logger.debug(f"Пользователь авторизован: {result}")
        return result
    
    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.logger.info("Выход из аккаунта")
        try:
            self.click_element(Locators.PERSONAL_ACCOUNT_BUTTON)
            self.wait_for_element(Locators.EXIT_BUTTON_PERSONAL_ACCOUNT)
            self.click_element(Locators.EXIT_BUTTON_PERSONAL_ACCOUNT)
            self.wait_for_element(Locators.ENTER_BUTTON_MAIN)
            self.logger.info("Успешный выход из аккаунта")
            return True
        except Exception as e:
            self.logger.error(f"Ошибка при выходе из аккаунта: {e}")
            return False