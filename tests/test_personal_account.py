import pytest
import time
from pages.main_page import MainPage
from pages.personal_account_page import PersonalAccountPage
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from utils.data import generate_email, generate_password, generate_name
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures('driver')
class TestPersonalAccount:
    def test_go_to_personal_account(self, driver):
        # Сначала регистрируем нового пользователя
        driver.get("https://stellarburgers.nomoreparties.site/register")
        reg_page = RegistrationPage(driver)
        email = generate_email()
        password = generate_password()
        reg_page.register_user(generate_name(), email, password)
        
        # Ждем редиректа на логин
        WebDriverWait(driver, 10).until(EC.url_contains("login"))
        
        # Теперь логинимся
        driver.get("https://stellarburgers.nomoreparties.site")
        main_page = MainPage(driver)
        main_page.click_login_button()
        
        login_page = LoginPage(driver)
        login_page.login(email, password)
        
        # Ждем, пока загрузится главная страница после входа
        WebDriverWait(driver, 10).until(
            EC.url_contains("stellarburgers")
        )
        
        # Добавляем небольшую задержку для стабилизации
        time.sleep(2)
        
        # Затем переходим в личный кабинет
        main_page.click_personal_account_button()
        
        # Ждем загрузки личного кабинета
        WebDriverWait(driver, 10).until(
            EC.url_contains("account")
        )
        
        personal_account_page = PersonalAccountPage(driver)
        
        # Сохраняем скриншот для отладки
        driver.save_screenshot("personal_account_debug.png")
        
        # Проверяем видимость профиля с увеличенным временем ожидания
        assert personal_account_page.is_profile_visible(15)

    def test_go_from_personal_account_to_constructor(self, driver):
        # Регистрируем и логинимся
        driver.get("https://stellarburgers.nomoreparties.site/register")
        reg_page = RegistrationPage(driver)
        email = generate_email()
        password = generate_password()
        reg_page.register_user(generate_name(), email, password)
        WebDriverWait(driver, 10).until(EC.url_contains("login"))
        
        driver.get("https://stellarburgers.nomoreparties.site")
        main_page = MainPage(driver)
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.login(email, password)
        
        # Ждем загрузки главной страницы
        WebDriverWait(driver, 10).until(
            EC.url_contains("stellarburgers")
        )
        time.sleep(2)
        
        main_page.click_personal_account_button()
        
        # Ждем загрузки личного кабинета
        WebDriverWait(driver, 10).until(
            EC.url_contains("account")
        )
        
        # Возвращаемся в конструктор через кнопку "Конструктор"
        main_page.click_constructor_button()
        
        # Ждем возврата на главную страницу
        WebDriverWait(driver, 10).until(
            EC.url_contains("stellarburgers")
        )
        
        assert "account" not in driver.current_url

    def test_go_from_personal_account_via_logo(self, driver):
        # Регистрируем и логинимся
        driver.get("https://stellarburgers.nomoreparties.site/register")
        reg_page = RegistrationPage(driver)
        email = generate_email()
        password = generate_password()
        reg_page.register_user(generate_name(), email, password)
        WebDriverWait(driver, 10).until(EC.url_contains("login"))
        
        driver.get("https://stellarburgers.nomoreparties.site")
        main_page = MainPage(driver)
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.login(email, password)
        
        # Ждем загрузки главной страницы
        WebDriverWait(driver, 10).until(
            EC.url_contains("stellarburgers")
        )
        time.sleep(2)
        
        main_page.click_personal_account_button()
        
        # Ждем загрузки личного кабинета
        WebDriverWait(driver, 10).until(
            EC.url_contains("account")
        )
        
        # Возвращаемся на главную через логотип
        main_page.click_logo()
        
        # Ждем возврата на главную страницу
        WebDriverWait(driver, 10).until(
            EC.url_contains("stellarburgers")
        )
        
        assert "account" not in driver.current_url