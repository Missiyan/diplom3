import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.account_page import AccountPage

@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_go_to_personal_account(self, driver):
        main = MainPage(driver)
        main.click_personal_account()
        login = LoginPage(driver)
        assert login.is_email_field_displayed()

    @allure.title("Переход в раздел «История заказов»") #черный экран после загрузки личного кабинета
    def test_go_to_order_history(self, driver, user_data):
        main = MainPage(driver)
        main.open_home()
        main.login_via_api(user_data["email"], user_data["password"])
        main.click_personal_account()
        account = AccountPage(driver)
        account.click_order_history()
        assert account.is_order_history_opened()

    @allure.title("Выход из аккаунта") #черный экран после загрузки личного кабинета
    def test_logout(self, driver, logged_in_main_page):
        main = logged_in_main_page
        main.click_personal_account()
        account = AccountPage(driver)
        account.click_logout()
        assert not main.is_user_logged_in()