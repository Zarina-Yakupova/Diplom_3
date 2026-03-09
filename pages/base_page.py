from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import allure
import logging
from logger_config import setup_logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = setup_logger(self.__class__.__name__)

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator, timeout=10):
        self.logger.info(f"Поиск элемента: {locator}")
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Найти все элементы {locator}")
    def find_elements(self, locator, timeout=10):
        self.logger.info(f"Поиск всех элементов: {locator}")
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    @allure.step("Кликнуть на элемент {locator}")
    def click_element(self, locator, timeout=10):
        self.logger.info(f"Клик по элементу: {locator}")
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            self.scroll_to_element(element)
            element.click()
            self.logger.debug("Клик выполнен успешно")
        except ElementClickInterceptedException as e:
            self.logger.warning(f"Элемент перекрыт, пробуем клик через JS: {e}")
            element = self.find_element(locator, timeout)
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Скролл к элементу")
    def scroll_to_element(self, element):
        self.logger.debug("Скролл к элементу")
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step("Нажать клавишу ESC")
    def press_esc(self):
        self.logger.info("Нажатие клавиши ESC")
        body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.ESCAPE)

    @allure.step("Перетаскивание элемента через JavaScript (старый метод)")
    def drag_and_drop_js(self, source_element, target_element):
        self.logger.info("Перетаскивание элемента через JavaScript (старый метод)")
        script = """
        function createEvent(type, options) {
            var event = new MouseEvent(type, {
                bubbles: true,
                cancelable: true,
                view: window,
                clientX: options.clientX,
                clientY: options.clientY
            });
            return event;
        }
        
        var source = arguments[0];
        var target = arguments[1];
        
        var sourceRect = source.getBoundingClientRect();
        var targetRect = target.getBoundingClientRect();
        
        var startX = sourceRect.left + sourceRect.width / 2;
        var startY = sourceRect.top + sourceRect.height / 2;
        var endX = targetRect.left + targetRect.width / 2;
        var endY = targetRect.top + targetRect.height / 2;
        
        source.dispatchEvent(createEvent('mousedown', {clientX: startX, clientY: startY}));
        
        setTimeout(function() {
            source.dispatchEvent(createEvent('mousemove', {clientX: endX, clientY: endY}));
            source.dispatchEvent(createEvent('mouseup', {clientX: endX, clientY: endY}));
        }, 100);
        """
        self.driver.execute_script(script, source_element, target_element)
        self.logger.info("Перетаскивание выполнено")
        return True

    @allure.step("Перетаскивание элемента с помощью DragEvent API")
    def drag_and_drop_with_events(self, source_locator, target_locator):

        self.logger.info(f"Перетаскивание элемента {source_locator} в {target_locator} через DragEvent")
        
        source_element = self.find_element(source_locator)
        target_element = self.find_element(target_locator)
        
        self.scroll_to_element(source_element)
        
        script = """
            var source = arguments[0];
            var target = arguments[1];

            // Создаем DataTransfer объект
            var dataTransfer = new DataTransfer();
            
            // dragstart
            var dragStartEvent = new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            source.dispatchEvent(dragStartEvent);

            // dragenter
            var dragEnterEvent = new DragEvent('dragenter', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            target.dispatchEvent(dragEnterEvent);

            // dragover
            var dragOverEvent = new DragEvent('dragover', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            target.dispatchEvent(dragOverEvent);

            // drop
            var dropEvent = new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            target.dispatchEvent(dropEvent);

            // dragend
            var dragEndEvent = new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            source.dispatchEvent(dragEndEvent);
        """
        
        try:
            self.driver.execute_script(script, source_element, target_element)
            self.logger.info("Перетаскивание через DragEvent выполнено успешно")
            return True
        except Exception as e:
            self.logger.error(f"Ошибка при перетаскивании через DragEvent: {e}")
            return False

    @allure.step("Ожидание условия")
    def wait_for_condition(self, condition, timeout=10, message="Условие не выполнено"):
        self.logger.debug(f"Ожидание условия: {message}")
        return WebDriverWait(self.driver, timeout).until(condition, message)

    @allure.step("Кликнуть на элемент и ждать загрузки")
    def click_and_wait(self, locator, wait_for_locator=None, timeout=10):
        self.logger.info(f"Клик с ожиданием: {locator}")
        self.click_element(locator, timeout)
        if wait_for_locator:
            self.wait_for_element(wait_for_locator, timeout)

    @allure.step('Клик через JavaScript (обходит перекрытие)')
    def click_js(self, locator):
        self.logger.info(f"Клик через JS: {locator}")
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст '{text}' в поле {locator}")
    def send_keys(self, locator, text, timeout=10):
        self.logger.info(f"Ввод текста '{text}' в поле: {locator}")
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator, timeout=10):
        self.logger.info(f"Получение текста элемента: {locator}")
        return self.find_element(locator, timeout).text

    @allure.step("Проверить видимость элемента {locator}")
    def is_element_visible(self, locator, timeout=10):
        self.logger.debug(f"Проверка видимости элемента: {locator}")
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            self.logger.debug(f"Элемент не видим: {locator}")
            return False

    @allure.step("Проверить невидимость элемента {locator}")
    def is_element_invisible(self, locator, timeout=10):
        self.logger.debug(f"Проверка невидимости элемента: {locator}")
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            self.logger.debug(f"Элемент видим: {locator}")
            return False

    @allure.step("Подождать элемент")
    def wait_for_element(self, locator, timeout=10):
        self.logger.info(f"Ожидание элемента: {locator}")
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Подождать исчезновение элемента")
    def wait_for_element_to_disappear(self, locator, timeout=10):
        self.logger.info(f"Ожидание исчезновения элемента: {locator}")
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Подождать изменение текста элемента")
    def wait_for_text_to_change(self, locator, old_text, timeout=10):
        self.logger.info(f"Ожидание изменения текста: {old_text}")
        def text_changed(driver):
            current_text = self.get_text(locator)
            return current_text != old_text
        return WebDriverWait(self.driver, timeout).until(text_changed)

    @allure.step("Подождать, пока текст элемента не станет определенным")
    def wait_for_text_to_be(self, locator, expected_text, timeout=10):
        self.logger.info(f"Ожидание текста '{expected_text}' в элементе: {locator}")
        return WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, expected_text)
        )

    @allure.step("Подождать, пока счетчик не станет больше {min_value}")
    def wait_for_counter_to_increase(self, locator, min_value=0, timeout=10):
        self.logger.info(f"Ожидание увеличения счетчика > {min_value}")
        def counter_increased(driver):
            try:
                element = driver.find_element(*locator)
                text = element.text.strip()
                if text and text.isdigit():
                    return int(text) > min_value
                return False
            except:
                return False
        
        try:
            WebDriverWait(self.driver, timeout).until(counter_increased)
            return True
        except TimeoutException:
            self.logger.warning(f"Счетчик не увеличился за {timeout} секунд")
            return False

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        url = self.driver.current_url
        self.logger.info(f"Текущий URL: {url}")
        return url