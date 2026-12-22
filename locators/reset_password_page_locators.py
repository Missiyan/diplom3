from selenium.webdriver.common.by import By

class ResetPasswordPageLocators:
    FIELD_PASSWORD = (By.XPATH, ".//input[@type='password' or @type='text']")
    ICON_HIDE_PASSWORD = (By.XPATH, ".//div[contains(@class, 'input__icon')]")
    FIELD_FRAMING_ILLUMINATION = (By.XPATH, ".//div[contains(@class, 'input_status_active')]")