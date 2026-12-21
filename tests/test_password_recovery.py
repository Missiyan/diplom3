import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from data import USER_PASSWORD


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_forgot_password_page(self, driver):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        login.click_forgot_password()
        forgot = ForgotPasswordPage(driver)
        assert forgot.is_recovery_form_displayed()

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_enter_email_and_restore(self, driver, user_data):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        login.click_forgot_password()
        forgot = ForgotPasswordPage(driver)
        forgot.enter_email(user_data["email"])
        forgot.click_restore()
        forgot.wait_reset_password_url()
        assert forgot.is_reset_password_url()

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_password_visibility_toggle(self, driver, user_data):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        login.click_forgot_password()
        forgot = ForgotPasswordPage(driver)
        forgot.enter_email(user_data["email"])
        forgot.click_restore()
        forgot.wait_reset_password_url()

        reset = ResetPasswordPage(driver)
        reset.enter_password(USER_PASSWORD)
        reset.click_show_password()
        assert reset.is_field_illuminated()