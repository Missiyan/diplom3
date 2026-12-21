from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from selenium.webdriver.common.by import By

class ForgotPasswordPage(BasePage):
    def enter_email(self, email):
        self.find(ForgotPasswordPageLocators.FIELD_EMAIL).send_keys(email)

    def click_restore(self):
        button = self.find(ForgotPasswordPageLocators.BUTTON_RECOVERY)
        self.wait_for_page_loaded()
        button.click()

    def is_recovery_form_displayed(self) -> bool:
        return self.is_displayed(ForgotPasswordPageLocators.TEXT_RECOVERY_FORM)

    def wait_reset_password_url(self):
        self.wait_until_url_contains("reset-password")

    def is_reset_password_url(self) -> bool:
        return "reset-password" in self.get_current_url()