import allure
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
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
    
    @allure.step("Проверить, что номер заказа появился в разделе 'В работе'")
    def is_order_in_work(self, order_number):
        self.logger.info(f"Поиск заказа №{order_number} в разделе 'В работе'")
        
        order_number_str = str(order_number).lstrip('0')
        self.logger.debug(f"Нормализованный номер для поиска: {order_number_str}")
        
        try:
            in_work_section = self.find_element(
                (By.XPATH, "//p[text()='В работе:']/following-sibling::ul"), 
                timeout=10
            )
            self.logger.debug("Раздел 'В работе' найден")
        except TimeoutException:
            self.logger.error("Раздел 'В работе' не найден")
            return False
        
        try:
            def order_appeared(driver):
                orders = in_work_section.find_elements(By.TAG_NAME, "li")
                self.logger.debug(f"Найдено заказов в работе: {len(orders)}")
                
                for order in orders:
                    order_text = order.text.strip()
                    order_number_display = order_text.lstrip('0')
                    
                    if order_number_str == order_number_display:
                        self.logger.info(f"Заказ №{order_number} найден в разделе 'В работе'")
                        return True
                return False
            
            WebDriverWait(self.driver, 20).until(order_appeared)
            return True
            
        except TimeoutException:
            self.logger.error(f"Заказ №{order_number} не найден после 20 секунд ожидания")
            return False
    
    @allure.step("Обновить страницу")
    def refresh_page(self):
        self.logger.info("Обновление страницы")
        self.driver.refresh()
        self.wait_for_order_feed()