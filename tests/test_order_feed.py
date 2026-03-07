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
        
        assert order_number != '9999', f"Получен некорректный номер заказа (заглушка): {order_number}"
        assert order_number, "Номер заказа пустой"
        assert order_number.isdigit(), f"Номер заказа должен содержать только цифры: {order_number}"
        
        main_page.close_order_confirmation()
        main_page.click_order_feed()
        
        counter_increased = feed_page.wait_for_total_orders_to_increase(old_total, timeout=15)
        assert counter_increased, f"Счетчик 'За всё время' не увеличился после создания заказа №{order_number}"
        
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
        
        assert order_number != '9999', f"Получен некорректный номер заказа (заглушка): {order_number}"
        assert order_number, "Номер заказа пустой"
        assert order_number.isdigit(), f"Номер заказа должен содержать только цифры: {order_number}"
        
        main_page.close_order_confirmation()
        main_page.click_order_feed()
        
        counter_increased = feed_page.wait_for_today_orders_to_increase(old_today, timeout=15)
        assert counter_increased, f"Счетчик 'За сегодня' не увеличился после создания заказа №{order_number}"
        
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
        
        assert order_number != '9999', f"Получен некорректный номер заказа (заглушка): {order_number}"
        assert order_number, "Номер заказа пустой"
        assert order_number.isdigit(), f"Номер заказа должен содержать только цифры: {order_number}"
        
        main_page.close_order_confirmation()
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        
        is_in_work = feed_page.is_order_in_work(order_number, timeout=20)
        assert is_in_work, f"Заказ №{order_number} не появился в разделе 'В работе' после 20 секунд ожидания"
        
        logger.info("Тест успешно завершен")
    
    @allure.title('Заказы пользователя отображаются в ленте заказов')
    def test_user_order_appears_in_feed(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        order_created = main_page.create_order()
        assert order_created, f"Не удалось создать заказ в браузере {driver.browser_name}"
        
        order_number = main_page.get_order_number()
        logger.info(f"Создан заказ №{order_number}")
        
        assert order_number != '9999', f"Получен некорректный номер заказа (заглушка): {order_number}"
        assert order_number, "Номер заказа пустой"
        assert order_number.isdigit(), f"Номер заказа должен содержать только цифры: {order_number}"
        
        main_page.close_order_confirmation()
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        
        is_in_feed = feed_page.is_order_in_feed(order_number, timeout=20)
        assert is_in_feed, f"Заказ №{order_number} не появился в ленте заказов"
        
        logger.info("Тест успешно завершен")
    
    @allure.title('При создании заказа увеличивается счетчик в ленте')
    def test_order_creation_increases_feed_counters(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        
        main_page = ConstructorPage(driver)
        main_page.login(TEST_EMAIL, TEST_PASSWORD)
        
        main_page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        
        old_total = feed_page.get_total_orders_count()
        old_today = feed_page.get_today_orders_count()
        logger.info(f"Старые значения - всего: {old_total}, сегодня: {old_today}")
        
        main_page.click_constructor()
        order_created = main_page.create_order()
        assert order_created, f"Не удалось создать заказ в браузере {driver.browser_name}"
        
        order_number = main_page.get_order_number()
        logger.info(f"Создан заказ №{order_number}")
        
        main_page.close_order_confirmation()
        main_page.click_order_feed()
        
        total_increased = feed_page.wait_for_total_orders_to_increase(old_total, timeout=15)
        today_increased = feed_page.wait_for_today_orders_to_increase(old_today, timeout=15)
        
        assert total_increased, f"Счетчик 'За всё время' не увеличился после создания заказа"
        assert today_increased, f"Счетчик 'За сегодня' не увеличился после создания заказа"
        
        logger.info("Тест успешно завершен")