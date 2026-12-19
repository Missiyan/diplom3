import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from locators.main_page_locators import MainPageLocators
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from data import URL_RESET_PASSWORD, TEXT_RECOVERY_FORM, USER_PASSWORD


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_forgot_password_page(self, driver):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        login.click_forgot_password()
        assert main.find(ForgotPasswordPageLocators.TEXT_RECOVERY_FORM).is_displayed()

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_enter_email_and_restore(self, driver, user_data):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        login.click_forgot_password()
        forgot = ForgotPasswordPage(driver)
        forgot.enter_email(user_data["email"])
        forgot.click_restore()
        forgot.wait_until_url_contains("reset-password")
        assert "reset-password" in driver.current_url

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_password_visibility_toggle(self, driver, user_data):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        login.click_forgot_password()
        forgot = ForgotPasswordPage(driver)
        forgot.enter_email(user_data["email"])
        forgot.click_restore()
        forgot.wait_until_url_contains("reset-password")

        reset = ResetPasswordPage(driver)
        reset.enter_password(USER_PASSWORD)
        reset.click_show_password()
        assert reset.is_field_illuminated()