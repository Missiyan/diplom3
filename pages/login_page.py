
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators

from selenium.webdriver.common.action_chains import ActionChains
class LoginPage(BasePage):


    def enter_email(self, email):
        field = self.find(LoginPageLocators.FIELD_EMAIL)
        self.driver.execute_script("""
            arguments[0].value = arguments[1];
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
        """, field, email)

    def enter_password(self, password):
        field = self.find(LoginPageLocators.FIELD_PASSWORD)
        self.driver.execute_script("""
            arguments[0].value = arguments[1];
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
        """, field, password)

    def click_login(self):
        button = self.find(LoginPageLocators.BUTTON_LOG_IN)
        print(f"Кнопка Войти: {button.get_attribute('class')}")
        button.click()
        print(f"URL после клика: {self.driver.current_url}")

    def click_forgot_password(self):
        self.wait_for_page_loaded()
        self.click_element(
            LoginPageLocators.BUTTON_RECOVERY_PASSWORD_PAGE
        )   

    def authorization(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()