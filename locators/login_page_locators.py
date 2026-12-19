
from selenium.webdriver.common.by import By

class LoginPageLocators:
    FIELD_EMAIL = (By.XPATH, ".//input[@type='text' and contains(@class, 'input__textfield')]")
    FIELD_PASSWORD = (By.XPATH, ".//input[@type='password']")
    BUTTON_LOG_IN = (By.XPATH, ".//button[text()='Войти']")
    BUTTON_RECOVERY_PASSWORD_PAGE = (By.XPATH, ".//*[contains(text(), 'Восстановить пароль')]")