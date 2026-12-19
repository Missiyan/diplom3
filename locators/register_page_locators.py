from selenium.webdriver.common.by import By
class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, ".//input[@name='name']")
    EMAIL_INPUT = (By.XPATH, "(.//input[@type='text' and contains(@class, 'input__textfield')])[2]")
    PASSWORD_INPUT = (By.XPATH, ".//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, ".//button[contains(text(), 'Зарегистрироваться')]")