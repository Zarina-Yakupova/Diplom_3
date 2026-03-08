import pytest
import allure
from selenium import webdriver
from urls import Urls
import logging
from logger_config import setup_logger

logger = setup_logger('tests')

@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser = request.param
    
    with allure.step(f'Запуск браузера {browser}'):
        logger.info(f"Запуск браузера: {browser}")
        
        if browser == 'chrome':
            options = webdriver.ChromeOptions()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--start-maximized')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_experimental_option('excludeSwitches', ['enable-logging'])
            
            driver = webdriver.Chrome(options=options)
            
        elif browser == 'firefox':
            options = webdriver.FirefoxOptions()
            options.add_argument('--width=1920')
            options.add_argument('--height=1080')
            
            driver = webdriver.Firefox(options=options)
        
        driver.get(Urls.MAIN_PAGE)
        
        driver.browser_name = browser
        
        logger.info(f"Браузер {browser} запущен, открыт URL: {Urls.MAIN_PAGE}")
    
    yield driver
    
    with allure.step(f'Закрытие браузера {browser}'):
        logger.info(f"Закрытие браузера: {browser}")
        driver.quit()