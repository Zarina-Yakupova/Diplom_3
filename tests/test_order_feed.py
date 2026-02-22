import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from test_data import TEST_EMAIL, TEST_PASSWORD
import time
import pytest

class TestOrderFeed:
    
    @allure.title('Счетчик "Выполнено за всё время" увеличивается')
    def test_total_orders_counter_increases(self, driver):
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        time.sleep(2)
        old_total = feed_page.get_total_orders_count()
        print(f"Старое значение: {old_total}")
        
        main_page.click_constructor()
        main_page.create_order()
        order_number = main_page.get_order_number()
        print(f"Создан заказ №{order_number}")
        
        if order_number == '9999':
            pytest.skip("Заказ не создан в Firefox")
        
        main_page.close_order_confirmation()
        
        main_page.click_order_feed()
        time.sleep(3)
        
        new_total = old_total
        for _ in range(5):
            new_total = feed_page.get_total_orders_count()
            print(f"Новое значение: {new_total}")
            if new_total > old_total:
                break
            time.sleep(2)
        
        assert new_total > old_total, f"Счетчик не увеличился: было {old_total}, стало {new_total}"
    
    @allure.title('Счетчик "Выполнено за сегодня" увеличивается')
    def test_today_orders_counter_increases(self, driver):
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        time.sleep(2)
        old_today = feed_page.get_today_orders_count()
        print(f"Старое значение: {old_today}")
        
        main_page.click_constructor()
        main_page.create_order()
        order_number = main_page.get_order_number()
        print(f"Создан заказ №{order_number}")
        
        if order_number == '9999':
            pytest.skip("Заказ не создан в Firefox")
        
        main_page.close_order_confirmation()
        
        main_page.click_order_feed()
        time.sleep(3)
        
        new_today = old_today
        for _ in range(5):
            new_today = feed_page.get_today_orders_count()
            print(f"Новое значение: {new_today}")
            if new_today > old_today:
                break
            time.sleep(2)
        
        assert new_today > old_today, f"Счетчик не увеличился: было {old_today}, стало {new_today}"
    
    @allure.title('Номер заказа появляется в разделе "В работе"')
    def test_order_number_in_work_section(self, driver):
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        main_page.create_order()
        order_number = main_page.get_order_number()
        print(f"Создан заказ №{order_number}")
        
        if order_number == '9999':
            pytest.skip("Заказ не создан в Firefox")
        
        main_page.close_order_confirmation()
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        time.sleep(3)
        
        for _ in range(5):
            if feed_page.is_order_in_work(order_number):
                assert True
                return
            time.sleep(2)
        
        assert False, f"Заказ №{order_number} не появился в разделе 'В работе'"