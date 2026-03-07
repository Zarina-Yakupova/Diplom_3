import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from test_data import TEST_EMAIL, TEST_PASSWORD
from locators import Locators
import logging
from logger_config import setup_logger

logger = setup_logger('test_main_page')

class TestMainFunctionality:
    
    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor_opens_constructor(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        page = ConstructorPage(driver)
        page.click_order_feed()
        page.click_constructor()
        assert page.is_on_main_page(), "Не удалось вернуться на главную страницу"
        logger.info("Тест успешно завершен")
    
    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_click_order_feed_opens_feed(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        page = ConstructorPage(driver)
        page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        assert feed_page.wait_for_order_feed(), "Лента заказов не загрузилась"
        logger.info("Тест успешно завершен")
    
    @allure.title('Клик на ингредиент открывает всплывающее окно')
    def test_click_ingredient_opens_popup(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        page = ConstructorPage(driver)
        page.click_fluorescent_bun()
        assert page.is_ingredient_details_visible(), "Окно с деталями не открылось"
        logger.info("Тест успешно завершен")
    
    @allure.title('Всплывающее окно закрывается крестиком')
    def test_close_ingredient_popup(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        page = ConstructorPage(driver)
        page.click_fluorescent_bun()
        page.close_ingredient_details()
        assert page.is_ingredient_details_closed(), "Окно с деталями не закрылось"
        logger.info("Тест успешно завершен")
    
    @allure.title('Счетчик ингредиента увеличивается при добавлении')
    def test_ingredient_counter_increases(self, driver):
        logger.info(f"Запуск теста для браузера: {driver.browser_name}")
        
        page = ConstructorPage(driver)
        page.login(TEST_EMAIL, TEST_PASSWORD)
        
        page.wait_for_element(Locators.MAKE_ORDER_BUTTON)
        
        assert page.is_element_visible(Locators.FLUORESCENT_BUN), "Ингредиент не виден на странице"
        
        old_count = page.get_ingredient_counter()
        logger.info(f"Старое значение счетчика: {old_count}")
        
        success = page.add_ingredient_to_order()
        logger.info(f"Успешность добавления: {success}")
        
        new_count = page.get_ingredient_counter()
        logger.info(f"Новое значение счетчика: {new_count}")
        
        assert success, f"Не удалось добавить ингредиент в браузере {driver.browser_name}"
        assert new_count > old_count, f"Счетчик не увеличился: было {old_count}, стало {new_count}"
        logger.info("Тест успешно завершен")