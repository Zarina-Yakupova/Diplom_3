import allure
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

class OrderFeedPage(BasePage):
    
    @allure.step("Дождаться загрузки ленты заказов")
    def wait_for_order_feed(self):
        return self.wait_for_element(Locators.ORDERS_LIST_BLOCK, timeout=10)
    
    @allure.step("Получить счетчик 'Выполнено за всё время'")
    def get_total_orders_count(self):
        time.sleep(2)
        for _ in range(3):
            try:
                text = self.get_text(Locators.ALL_ORDERS_COUNTER, timeout=5)
                return int(text)
            except:
                time.sleep(1)
        return 0
    
    @allure.step("Получить счетчик 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        time.sleep(2)
        for _ in range(3):
            try:
                text = self.get_text(Locators.TODAY_ORDERS_COUNTER, timeout=5)
                return int(text)
            except:
                time.sleep(1)
        return 0
    
    @allure.step("Проверить, что номер заказа появился в разделе 'В работе'")
    def is_order_in_work(self, order_number):
        print(f"\nИщем заказ №{order_number} в разделе 'В работе'")
        
        time.sleep(3)
        
        try:
            in_work_section = self.find_element((By.XPATH, "//p[text()='В работе:']/following-sibling::ul"), timeout=10)
            print("✓ Раздел 'В работе' найден")
            
            orders = in_work_section.find_elements(By.TAG_NAME, "li")
            print(f"Найдено заказов в работе: {len(orders)}")
            
            for order in orders:
                order_text = order.text
                print(f"Заказ в работе: {order_text}")
                if str(order_number) in order_text:
                    print(f"✓ Заказ №{order_number} найден!")
                    return True
            
            print(f"✗ Заказ №{order_number} не найден")
            return False
            
        except Exception as e:
            print(f"Ошибка при поиске заказа: {e}")
            return False
    
    @allure.step("Обновить страницу")
    def refresh_page(self):
        self.driver.refresh()
        time.sleep(2)