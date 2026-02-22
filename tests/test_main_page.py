import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from test_data import TEST_EMAIL, TEST_PASSWORD

class TestMainFunctionality:
    
    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor_opens_constructor(self, driver):
        page = ConstructorPage(driver)
        page.click_order_feed()
        page.click_constructor()
        assert page.is_on_main_page()
    
    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_click_order_feed_opens_feed(self, driver):
        page = ConstructorPage(driver)
        page.click_order_feed()
        feed_page = OrderFeedPage(driver)
        assert feed_page.wait_for_order_feed()
    
    @allure.title('Клик на ингредиент открывает всплывающее окно')
    def test_click_ingredient_opens_popup(self, driver):
        page = ConstructorPage(driver)
        page.click_fluorescent_bun()
        assert page.is_ingredient_details_visible()
    
    @allure.title('Всплывающее окно закрывается крестиком')
    def test_close_ingredient_popup(self, driver):
        page = ConstructorPage(driver)
        page.click_fluorescent_bun()
        page.close_ingredient_details()
        assert page.is_ingredient_details_closed()
    
    @allure.title('Счетчик ингредиента увеличивается при добавлении')
    def test_ingredient_counter_increases(self, driver):
        page = ConstructorPage(driver)
        page.login(TEST_EMAIL, TEST_PASSWORD)
        
        old_count = page.get_ingredient_counter()
        page.add_ingredient_to_order()
        new_count = page.get_ingredient_counter()
        
        assert new_count > old_count, f"Счетчик не увеличился: было {old_count}, стало {new_count}"