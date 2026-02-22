import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from urls import Urls


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):

    browser = request.param
    
    with allure.step(f'Запуск браузера {browser}'):
        if browser == 'chrome':
            options = webdriver.ChromeOptions()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_experimental_option('excludeSwitches', ['enable-logging'])
            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            
        elif browser == 'firefox':
            options = webdriver.FirefoxOptions()
            options.add_argument('--width=1920')
            options.add_argument('--height=1080')
            options.log.level = "fatal"  
            
            service = FirefoxService(
                GeckoDriverManager().install(),
                service_args=['--log', 'fatal'],
                log_output='NUL'  
            )
            driver = webdriver.Firefox(service=service, options=options)
        
        driver.maximize_window()
        driver.get(Urls.MAIN_PAGE)
        
        driver.browser = browser
    
    yield driver
    
    with allure.step(f'Закрытие браузера {browser}'):
        driver.quit()