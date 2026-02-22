import allure
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

class ConstructorPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.browser_name = getattr(driver, 'browser_name', 'chrome')
    
    @allure.step("Кликнуть на 'Конструктор' в шапке")
    def click_constructor(self):
        self.click_element(Locators.CONSTRUCTOR_BUTTON)
        time.sleep(1)
    
    @allure.step("Кликнуть на 'Лента заказов' в шапке")
    def click_order_feed(self):
        self.click_element(Locators.ORDER_LIST_BUTTON)
        time.sleep(1)
    
    @allure.step("Кликнуть на ингредиент 'Флюоресцентная булка'")
    def click_fluorescent_bun(self):
        self.click_element(Locators.FLUORESCENT_BUN)
    
    @allure.step("Проверить видимость окна с деталями ингредиента")
    def is_ingredient_details_visible(self):
        return self.is_element_visible(Locators.INGREDIENT_DETAILS_TITLE, timeout=5)
    
    @allure.step("Закрыть окно с деталями ингредиента")
    def close_ingredient_details(self):
        self.click_element(Locators.INGREDIENT_DETAILS_EXIT_BUTTON)
        time.sleep(1)
    
    @allure.step("Проверить, что окно с деталями закрыто")
    def is_ingredient_details_closed(self):
        return self.is_element_invisible(Locators.INGREDIENT_DETAILS_TITLE, timeout=5)
    
    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self):
        if self.browser_name == 'firefox':
            return self._add_ingredient_firefox()
        else:
            return self._add_ingredient_chrome()
    
    def _add_ingredient_chrome(self):
    
        try:
            ingredient = self.find_element(Locators.FLUORESCENT_BUN)
            basket = self.find_element(Locators.BURGER_BASKET)
            
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ingredient)
            time.sleep(1)
            
            actions = ActionChains(self.driver)
            actions.drag_and_drop(ingredient, basket).perform()
            time.sleep(2)
            return True
        except:
            return False
    
    def _add_ingredient_firefox(self):
    
        try:
            ingredient = self.find_element(Locators.FLUORESCENT_BUN)
            
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ingredient)
            time.sleep(1)
            
            ingredient.click()
            time.sleep(1)
            
            try:
                close_button = self.find_element(Locators.INGREDIENT_DETAILS_EXIT_BUTTON, timeout=2)
                close_button.click()
                time.sleep(1)
            except:
                pass
            
            actions = ActionChains(self.driver)
            actions.double_click(ingredient).perform()
            time.sleep(2)
            
            try:
                counter = self.find_element(Locators.FLUORESCENT_BUN_COUNTER, timeout=3)
                if int(counter.text) > 0:
                    return True
            except:
                pass
            
            self.driver.execute_script("""
                // Находим элемент корзины
                var basket = document.querySelector('ul[class*="BurgerConstructor_basket__list"]');
                var ingredient = arguments[0];
                
                // Создаем события для drag and drop
                var dragStartEvent = new MouseEvent('dragstart', {bubbles: true});
                var dragEndEvent = new MouseEvent('dragend', {bubbles: true});
                var dropEvent = new MouseEvent('drop', {bubbles: true});
                
                ingredient.dispatchEvent(dragStartEvent);
                basket.dispatchEvent(dropEvent);
                ingredient.dispatchEvent(dragEndEvent);
            """, ingredient)
            time.sleep(2)
            
            try:
                counter = self.find_element(Locators.FLUORESCENT_BUN_COUNTER, timeout=3)
                return int(counter.text) > 0
            except:
                return False
                
        except Exception as e:
            print(f"Ошибка в Firefox: {e}")
            return False
    
    @allure.step("Получить счетчик ингредиента")
    def get_ingredient_counter(self):
        try:
            time.sleep(1)
            counter = self.find_element(Locators.FLUORESCENT_BUN_COUNTER, timeout=5)
            return int(counter.text)
        except:
            return 0
    
    @allure.step("Залогиниться")
    def login(self, email, password):
        self.click_element(Locators.ENTER_BUTTON_MAIN)
        time.sleep(1)
        self.send_keys(Locators.EMAIL_INPUT, email)
        self.send_keys(Locators.PASSWORD_INPUT, password)
        self.click_element(Locators.ENTER_BUTTON)
        time.sleep(2)
    
    @allure.step("Создать заказ")
    def create_order(self):
    
        if self.browser_name == 'firefox':
            return self._create_order_firefox()
        else:
            return self._create_order_chrome()
    
    def _create_order_chrome(self):
    
        self.add_ingredient_to_order()
        self.click_element(Locators.MAKE_ORDER_BUTTON)
        self.wait_for_element(Locators.ORDER_ID_IN_POPUP, timeout=15)
    
    def _create_order_firefox(self):
     
        max_attempts = 3
        for attempt in range(max_attempts):
            print(f"Попытка {attempt + 1} добавления ингредиента в Firefox")
            success = self.add_ingredient_to_order()
            
            counter = self.get_ingredient_counter()
            print(f"Счетчик после попытки: {counter}")
            
            if counter > 0:
                print("✓ Ингредиент успешно добавлен!")
                break
            else:
                print("✗ Ингредиент не добавился, пробуем еще раз")
                time.sleep(2)
        
        self.click_element(Locators.MAKE_ORDER_BUTTON)
        time.sleep(3)
        
        try:
            self.wait_for_element(Locators.ORDER_ID_IN_POPUP, timeout=20)
        except:
            print("Окно заказа не появилось")
    
    @allure.step("Получить номер заказа")
    def get_order_number(self):
        wait = WebDriverWait(self.driver, 20)
        
        def wait_for_real_order_number(_):
            try:
                order_element = self.find_element(Locators.ORDER_ID_IN_POPUP)
                order_text = order_element.text.strip('#')
                return order_text if order_text and order_text != '9999' else False
            except:
                return False
        
        try:
            real_order_number = wait.until(wait_for_real_order_number)
            return real_order_number
        except:
            try:
                return self.get_text(Locators.ORDER_ID_IN_POPUP).strip('#')
            except:
                return "0"
    
    @allure.step("Закрыть окно подтверждения заказа")
    def close_order_confirmation(self):
        try:
            self.click_element(Locators.POPUP_CLOSE_BUTTON)
            time.sleep(1)
        except:
            pass
    
    @allure.step("Проверить, что мы на главной")
    def is_on_main_page(self):
        return self.is_element_visible(Locators.CONSTRUCTOR_TITLE, timeout=5)