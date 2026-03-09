import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_site_loads(driver):

    print(f"\nТекущий URL: {driver.current_url}")
    print(f"Заголовок страницы: {driver.title}")
    
    wait = WebDriverWait(driver, 10)
    body = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    print("Страница загружена!")
    
    try:
        button = driver.find_element(By.XPATH, "//button[text()='Войти в аккаунт']")
        print("✅ Кнопка 'Войти в аккаунт' найдена")
    except:
        print("❌ Кнопка 'Войти в аккаунт' НЕ найдена")
        
        buttons = driver.find_elements(By.TAG_NAME, "button")
        print(f"Всего кнопок на странице: {len(buttons)}")
        for i, btn in enumerate(buttons[:5]):
            print(f"Кнопка {i+1}: текст='{btn.text}'")