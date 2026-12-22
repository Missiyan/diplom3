from pages.base_page import BasePage
from locators.reset_password_page_locators import ResetPasswordPageLocators

class ResetPasswordPage(BasePage):
    def enter_password(self, password):
        self.find(ResetPasswordPageLocators.FIELD_PASSWORD).send_keys(password)

    def click_show_password(self):
        self.click(ResetPasswordPageLocators.ICON_HIDE_PASSWORD)
        
    def is_field_illuminated(self):
        field = self.find(ResetPasswordPageLocators.FIELD_FRAMING_ILLUMINATION)
        return field.is_displayed()