#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager


CONFIG = {
    'base_url': 'https://demoqa.com/buttons',
    'window_size': (1920, 1080),
}


LOCATORS = {
    'double_click_button': (By.XPATH,"//button[@id='doubleClickBtn']"),
    'right_click_button': (By.XPATH, "//button[@id='rightClickBtn']"),
    'left_click_button': (By.XPATH, "//button[text()='Click Me']"),
    'double_click_result': (By.XPATH, "//p[@id='doubleClickMessage']"),
    'right_click_result': (By.XPATH, "//p[@id='rightClickMessage']"),
    'left_click_result': (By.XPATH, "//p[@id='dynamicClickMessage']"),
}


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def mouse_click(driver, locator, result, mode = 0):
    # Выбор метода клика в зависимости от режима
    match mode:
        case 0: # Стандартное нажатие на клавишу мыши
            ActionChains(driver).click(driver.find_element(*locator)).perform()
        case 1: # Двойное нажатие на клавишу мыши
            ActionChains(driver).double_click(driver.find_element(*locator)).perform()
        case 2: # Нажатие правой клавиши мыши
            ActionChains(driver).context_click(driver.find_element(*locator)).perform()

    time.sleep(1) # Задержка
    # Проверка вывода сообщения о клике
    check_correct_clicking(driver, result)


def check_correct_clicking(driver, result):
    # Попытка найти сообщение о клике
    try:
        driver.find_element(*result)
    except NoSuchElementException:
        print('Сообщение должно быть выведено')


def main(): # Основная программа
    driver = None
    try:
        # Получение web драйвера браузера Chrome
        driver = webdriver.Chrome(
            options=get_options(),
            service=ChromeService(ChromeDriverManager().install())
        )
        # Переход на указанную страницу в браузере
        driver.get(CONFIG.get('base_url'))
        # Установка размера окна браузера в разрешение 1920x1080 (FHD)
        driver.set_window_size(*CONFIG.get('window_size'))
        print("Сайт открыт\n")

        # Нажатие на кнопку мыши в режиме двойного клика
        mouse_click(
            driver,
            LOCATORS.get('double_click_button'),
            LOCATORS.get('double_click_result'),
            1
        )
        print('Двойное нажатие произведено')

        # Нажатие на кнопку мыши в режиме ПКМ
        mouse_click(
            driver,
            LOCATORS.get('right_click_button'),
            LOCATORS.get('right_click_result'),
            2
        )
        print('Нажатие правой кнопкой мыши произведено')

        # Нажатие на кнопку мыши в режиме ЛКМ
        mouse_click(
            driver,
            LOCATORS.get('left_click_button'),
            LOCATORS.get('left_click_result')
        )
        print('Стандартное нажатие произведено')

    finally:
        if driver:
            time.sleep(1) #Задержка
            driver.quit() # Закрытие браузера
            print("\nСайт закрыт")
        else:
            print("Драйвер отсутсвует")


if __name__ == '__main__':
    main()