import allure
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class OrderFeedPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Инициализация OrderFeedPage")
    
    @allure.step("Дождаться загрузки ленты заказов")
    def wait_for_order_feed(self):
        self.logger.info("Ожидание загрузки ленты заказов")
        return self.wait_for_element(Locators.ORDERS_LIST_BLOCK)
    
    @allure.step("Получить счетчик 'Выполнено за всё время'")
    def get_total_orders_count(self):
        try:
            text = self.get_text(Locators.ALL_ORDERS_COUNTER, timeout=5)
            count = int(text)
            self.logger.info(f"Счетчик 'Выполнено за всё время': {count}")
            return count
        except Exception as e:
            self.logger.error(f"Ошибка при получении счетчика 'Выполнено за всё время': {e}")
            return 0
    
    @allure.step("Получить счетчик 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        try:
            text = self.get_text(Locators.TODAY_ORDERS_COUNTER, timeout=5)
            count = int(text)
            self.logger.info(f"Счетчик 'Выполнено за сегодня': {count}")
            return count
        except Exception as e:
            self.logger.error(f"Ошибка при получении счетчика 'Выполнено за сегодня': {e}")
            return 0
    
    @allure.step("Ожидать увеличения счетчика 'Выполнено за всё время'")
    def wait_for_total_orders_to_increase(self, old_value, timeout=30):
        self.logger.info(f"Ожидание увеличения счетчика 'За всё время' с {old_value}")
        
        def counter_increased(driver):
            current_value = self.get_total_orders_count()
            self.logger.debug(f"Текущее значение счетчика: {current_value}")
            return current_value > old_value
        
        try:
            self.wait_for_condition(counter_increased, timeout=timeout, 
                                   message=f"Счетчик 'За всё время' не увеличился с {old_value}")
            new_value = self.get_total_orders_count()
            self.logger.info(f"Счетчик увеличился: {old_value} -> {new_value}")
            return True
        except TimeoutException:
            current_value = self.get_total_orders_count()
            self.logger.error(f"Счетчик не увеличился за {timeout} секунд. Было: {old_value}, стало: {current_value}")
            return False
    
    @allure.step("Ожидать увеличения счетчика 'Выполнено за сегодня'")
    def wait_for_today_orders_to_increase(self, old_value, timeout=30):
        self.logger.info(f"Ожидание увеличения счетчика 'За сегодня' с {old_value}")
        
        def counter_increased(driver):
            current_value = self.get_today_orders_count()
            self.logger.debug(f"Текущее значение счетчика: {current_value}")
            return current_value > old_value
        
        try:
            self.wait_for_condition(counter_increased, timeout=timeout,
                                   message=f"Счетчик 'За сегодня' не увеличился с {old_value}")
            new_value = self.get_today_orders_count()
            self.logger.info(f"Счетчик увеличился: {old_value} -> {new_value}")
            return True
        except TimeoutException:
            current_value = self.get_today_orders_count()
            self.logger.error(f"Счетчик не увеличился за {timeout} секунд. Было: {old_value}, стало: {current_value}")
            return False
    
    @allure.step("Проверить, что номер заказа появился в разделе 'В работе'")
    def is_order_in_work(self, order_number, timeout=30):
        self.logger.info(f"Поиск заказа №{order_number} в разделе 'В работе'")
        
        order_number_str = str(order_number).lstrip('0')
        self.logger.debug(f"Нормализованный номер для поиска: {order_number_str}")
        
        try:
            in_work_section = self.find_element(
                Locators.ORDERS_IN_PROGRESS_SECTION, 
                timeout=10
            )
            self.logger.debug("Раздел 'В работе' найден")
        except TimeoutException:
            self.logger.error("Раздел 'В работе' не найден")
            return False
        
        try:
            def order_appeared(driver):
                orders = in_work_section.find_elements(*Locators.ORDER_IN_PROGRESS_ITEM)
                self.logger.debug(f"Найдено заказов в работе: {len(orders)}")
                
                for order in orders:
                    order_text = order.text.strip()
                    order_number_display = order_text.lstrip('0')
                    
                    if order_number_str == order_number_display:
                        self.logger.info(f"Заказ №{order_number} найден в разделе 'В работе'")
                        return True
                return False
            
            self.wait_for_condition(order_appeared, timeout=timeout,
                                   message=f"Заказ №{order_number} не появился в разделе 'В работе'")
            return True
            
        except TimeoutException:
            self.logger.error(f"Заказ №{order_number} не найден после {timeout} секунд ожидания")
            return False
    
    @allure.step("Проверить, что заказ появился в ленте заказов")
    def is_order_in_feed(self, order_number, timeout=30):
        self.logger.info(f"Поиск заказа №{order_number} в ленте заказов")
        
        order_number_str = str(order_number).lstrip('0')
        self.logger.debug(f"Нормализованный номер для поиска: {order_number_str}")
        
        try:
            def order_appeared(driver):
                orders = self.find_elements(Locators.FIRST_ORDER_IN_ORDER_LIST, timeout=3)
                self.logger.debug(f"Найдено заказов в ленте: {len(orders)}")
                
                for order in orders:
                    order_text = order.text
                    if order_number_str in order_text:
                        self.logger.info(f"Заказ №{order_number} найден в ленте")
                        return True
                return False
            
            self.wait_for_condition(order_appeared, timeout=timeout,
                                   message=f"Заказ №{order_number} не появился в ленте заказов")
            return True
            
        except TimeoutException:
            self.logger.error(f"Заказ №{order_number} не найден после {timeout} секунд ожидания")
            return False
    
    @allure.step("Обновить страницу")
    def refresh_page(self):
        self.logger.info("Обновление страницы")
        self.driver.refresh()
        self.wait_for_order_feed()