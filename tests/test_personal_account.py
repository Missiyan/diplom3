import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from locators.main_page_locators import MainPageLocators
from locators.account_page_locators import AccountPageLocators
from data import URL_HOME, URL_LOGIN, URL_ORDER_HISTORY
from locators.login_page_locators import LoginPageLocators

@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_go_to_personal_account(self, driver):
        main = MainPage(driver)
        main.click_personal_account()
        assert main.find(LoginPageLocators.FIELD_EMAIL).is_displayed()

    @allure.title("Переход в раздел «История заказов»") #?? черный экран после загрузки личного кабинета
    def test_go_to_order_history(self, driver, user_data):
        main = MainPage(driver)
        driver.get(URL_HOME)
        main.login_via_api(user_data["email"], user_data["password"])
        assert "login" not in driver.current_url, f"Пользователь не залогинен, URL: {driver.current_url}"
        main.click_personal_account()
        assert "account" in driver.current_url, f"Не в личном кабинете, URL: {driver.current_url}"
        account = AccountPage(driver)
        account.click_order_history()
        assert "order-history" in driver.current_url

    @allure.title("Выход из аккаунта") #черный экран после загрузки личного кабинета
    def test_logout(self, driver, user_data):
        main = MainPage(driver)
        driver.get(URL_HOME)
        main.login_via_api(user_data["email"], user_data["password"])
        assert "login" not in driver.current_url, f"Пользователь не залогинен, URL: {driver.current_url}"
        main.click_personal_account()
        assert "account" in driver.current_url, f"Не в личном кабинете, URL: {driver.current_url}"
        account = AccountPage(driver)
        account.click_logout()
        assert "login" in driver.current_url