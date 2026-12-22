from pages.base_page import BasePage
from locators.register_page_locators import RegisterPageLocators

class RegisterPage(BasePage):

    def enter_name(self, name):
        field = self.find(RegisterPageLocators.NAME_INPUT)
        field.click()
        field.send_keys(name)

    def enter_email(self, email):
        field = self.find(RegisterPageLocators.EMAIL_INPUT)
        field.click()
        field.send_keys(email)

    def enter_password(self, password):
        field = self.find(RegisterPageLocators.PASSWORD_INPUT)
        field.click()
        field.send_keys(password)

    def click_register(self):
        self.click_element(RegisterPageLocators.REGISTER_BUTTON)

    def register(self, name, email, password):
        self.enter_name(name)
        self.enter_email(email)
        self.enter_password(password)
        self.click_register()