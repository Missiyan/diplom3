import allure
from pages.main_page import MainPage

@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_constructor(self, driver):
        main = MainPage(driver)
        main.click_constructor()
        assert main.is_constructor_text_displayed()

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_order_feed(self, driver):
        main = MainPage(driver)
        main.click_order_feed()
        assert main.is_order_feed_opened()

    @allure.title("Клик на ингредиент открывает всплывающее окно")
    def test_click_ingredient_opens_modal(self, driver):
        main = MainPage(driver)
        main.click_ingredient()
        assert main.is_ingredient_modal_opened()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_modal_closes(self, opened_ingredient_modal):
        main = opened_ingredient_modal
        main.close_ingredient_details()
        assert main.is_ingredient_modal_closed()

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
        main.open_home()
        main.login_via_api(user_data["email"], user_data["password"])

        main.click_constructor()
        main.drag_ingredient_to_order(index=1)
        main.click_place_order()
        main.wait_order_id_visible()
        assert main.is_order_id_displayed()