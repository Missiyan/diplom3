from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:
    FIELD_EMAIL = (By.XPATH, ".//input[@class='text input__textfield text_type_main-default']")
    BUTTON_RECOVERY = (By.XPATH, ".//button[contains(text(), 'Восстановить')]")
    TEXT_RECOVERY_FORM = (By.XPATH, "//h2[text()='Восстановление пароля']")