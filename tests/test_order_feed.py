import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from test_data import TEST_EMAIL, TEST_PASSWORD
from locators import Locators
import logging
from logger_config import setup_logger
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = setup_logger('test_order_feed')

class TestOrderFeed:
    
    @allure.title('Счетчик "Выполнено за всё время" увеличивается')
    def test_total_orders_counter_increases(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        
        old_total = feed_page.get_total_orders_count()
        logger.info(f"Старое значение счетчика 'За всё время': {old_total}")
        
        main_page.click_constructor()
        
        order_created = main_page.create_order()
        assert order_created, f"Не удалось создать заказ в браузере {driver.browser_name}"
        
        order_number = main_page.get_order_number()
        logger.info(f"Создан заказ №{order_number}")
        
        assert order_number != '9999', f"Получен некорректный номер заказа: {order_number}"
        assert order_number, "Номер заказа пустой"
        
        main_page.close_order_confirmation()
        
        main_page.click_order_feed()
        
        def counter_increased(driver):
            new_total = feed_page.get_total_orders_count()
            return new_total > old_total
        
        try:
            WebDriverWait(driver, 10).until(counter_increased)
            new_total = feed_page.get_total_orders_count()
            logger.info(f"Новое значение счетчика 'За всё время': {new_total}")
            assert new_total > old_total, f"Счетчик не увеличился: было {old_total}, стало {new_total}"
        except Exception as e:
            new_total = feed_page.get_total_orders_count()
            logger.error(f"Счетчик не увеличился за 10 секунд: было {old_total}, стало {new_total}")
            assert False, f"Счетчик не увеличился после создания заказа: было {old_total}, стало {new_total}"
        
        logger.info("Тест успешно завершен")
    
    @allure.title('Счетчик "Выполнено за сегодня" увеличивается')
    def test_today_orders_counter_increases(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        
        old_today = feed_page.get_today_orders_count()
        logger.info(f"Старое значение счетчика 'За сегодня': {old_today}")
        
        main_page.click_constructor()
        
        order_created = main_page.create_order()
        assert order_created, f"Не удалось создать заказ в браузере {driver.browser_name}"
        
        order_number = main_page.get_order_number()
        logger.info(f"Создан заказ №{order_number}")
        
        assert order_number != '9999', f"Получен некорректный номер заказа: {order_number}"
        assert order_number, "Номер заказа пустой"
        
        main_page.close_order_confirmation()
        
        main_page.click_order_feed()
        
        def counter_increased(driver):
            new_today = feed_page.get_today_orders_count()
            return new_today > old_today
        
        try:
            WebDriverWait(driver, 10).until(counter_increased)
            new_today = feed_page.get_today_orders_count()
            logger.info(f"Новое значение счетчика 'За сегодня': {new_today}")
            assert new_today > old_today, f"Счетчик не увеличился: было {old_today}, стало {new_today}"
        except Exception as e:
            new_today = feed_page.get_today_orders_count()
            logger.error(f"Счетчик не увеличился за 10 секунд: было {old_today}, стало {new_today}")
            assert False, f"Счетчик не увеличился после создания заказа: было {old_today}, стало {new_today}"
        
        logger.info("Тест успешно завершен")
    
    @allure.title('Номер заказа появляется в разделе "В работе"')
    def test_order_number_in_work_section(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        order_created = main_page.create_order()
        assert order_created, f"Не удалось создать заказ в браузере {driver.browser_name}"
        
        order_number = main_page.get_order_number()
        logger.info(f"Создан заказ №{order_number}")
        
        assert order_number != '9999', f"Получен некорректный номер заказа: {order_number}"
        assert order_number, "Номер заказа пустой"
        
        main_page.close_order_confirmation()
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        
        is_in_work = feed_page.is_order_in_work(order_number)
        assert is_in_work, f"Заказ №{order_number} не появился в разделе 'В работе'"
        
        logger.info("Тест успешно завершен")