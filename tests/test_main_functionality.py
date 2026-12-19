import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from locators.main_page_locators import MainPageLocators
from locators.base_locators import BaseLocators
from data import TEXT_COLLECT_BURGER, TEXT_ORDER_ID, URL_HOME

@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_constructor(self, driver):
        main = MainPage(driver)
        main.click_constructor()
        assert main.find(MainPageLocators.TEXT_COLLECT_BURGER).text == TEXT_COLLECT_BURGER

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_order_feed(self, driver):
        main = MainPage(driver)
        main.click_order_feed()
        assert main.find(MainPageLocators.TEXT_ORDER_FEED).is_displayed()

    @allure.title("Клик на ингредиент открывает всплывающее окно")
    def test_click_ingredient_opens_modal(self, driver):
        main = MainPage(driver)
        main.click_ingredient()
        assert main.find(MainPageLocators.TEXT_INGREDIENT_DETAILS).is_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_modal_closes(self, driver):
        main = MainPage(driver)
        main.click_ingredient()
        assert main.find(MainPageLocators.TEXT_INGREDIENT_DETAILS).is_displayed()
        main.close_ingredient_details()
        main.wait_until_invisible(MainPageLocators.TEXT_INGREDIENT_DETAILS)
        assert not main.find(MainPageLocators.TEXT_INGREDIENT_DETAILS).is_displayed()

    @allure.title("При добавлении ингредиента увеличивается каунтер")
    def test_ingredient_counter_increases(self, driver):
        main = MainPage(driver)
        before = main.get_ingredient_counter(index=1)
        main.drag_ingredient_to_order(index=1)
        after = main.get_ingredient_counter(index=1)
        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_order(self, driver, user_data):
        main = MainPage(driver)
        driver.get(URL_HOME)
        main.login_via_api(user_data["email"], user_data["password"])
        assert "login" not in driver.current_url, f"Пользователь не залогинен, URL: {driver.current_url}"

        main.click_constructor()
        main.drag_ingredient_to_order(index=3)
        main.click_place_order()
        main.wait_until_visible(MainPageLocators.TEXT_ORDER_ID)
        assert main.find(MainPageLocators.TEXT_ORDER_ID).is_displayed()