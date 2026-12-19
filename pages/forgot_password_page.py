from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from selenium.webdriver.common.by import By

class ForgotPasswordPage(BasePage):
    def enter_email(self, email):
        self.find(ForgotPasswordPageLocators.FIELD_EMAIL).send_keys(email)

    def click_restore(self):
        button = self.find(ForgotPasswordPageLocators.BUTTON_RECOVERY)
        print(f"Кнопка Восстановить: {button.get_attribute('class')}")
        self.wait_for_page_loaded()
        button.click()