import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.account_page import AccountPage
from locators.base_locators import BaseLocators
from data import TEXT_COMPOSITION, URL_HOME

@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_window_details_order(self, driver):
        main = MainPage(driver)
        main.click_order_feed()
        feed = OrderFeedPage(driver)
        feed.click_order()
        actually_text = feed.check_window_details_order()
        assert TEXT_COMPOSITION in actually_text

    @allure.title("Заказы из истории отображаются в ленте заказов")
    def test_user_orders_in_feed(self, driver, user_data): #черный экран после загрузки личного кабинета
        main = MainPage(driver)
        main.open_home()
        main.login_via_api(user_data["email"], user_data["password"])

        main.click_constructor()
        main.drag_ingredient_to_order(index=1)
        main.click_place_order()
        main.wait_in_order_id_visible()
        order_number = main.get_order_id()
        main.close_order_modal()

        main.click_personal_account()
        account = AccountPage(driver)
        account.click_order_history()
        number_in_history = account.is_order_in_history(order_number)

        main.click_order_feed()
        feed = OrderFeedPage(driver)
        number_in_feed = feed.is_order_in_feed(order_number)

        assert number_in_history == number_in_feed

    @allure.title("Счётчик «Выполнено за всё время» увеличивается")
    def test_total_done_all_time_increases(self, driver, user_data):
        main = MainPage(driver)
        main.open_home()
        main.login_via_api(user_data["email"], user_data["password"])

        main.click_order_feed()
        feed = OrderFeedPage(driver)
        before = feed.get_total_done_all_time()

        main.click_constructor()
        main.drag_ingredient_to_order(index=1)
        main.click_place_order()
        main.wait_in_order_id_visible()
        main.close_order_modal()

        main.refresh()
        main.click_order_feed()
        after = feed.get_total_done_all_time()
        assert after > before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается")
    def test_total_done_today_increases(self, driver, user_data):
        main = MainPage(driver)
        main.open_home()
        main.login_via_api(user_data["email"], user_data["password"])

        main.click_order_feed()
        feed = OrderFeedPage(driver)
        before = feed.get_total_done_today()

        main.click_constructor()
        main.drag_ingredient_to_order(index=1)
        main.click_place_order()
        main.wait_in_order_id_visible()
        main.close_order_modal()

        main.refresh()
        main.click_order_feed()
        after = feed.get_total_done_today()
        assert after > before

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_number_in_progress(self, driver, user_data):
        main = MainPage(driver)
        main.open_home()
        main.login_via_api(user_data["email"], user_data["password"])

        main.click_constructor()
        main.drag_ingredient_to_order(index=1)
        main.click_place_order()
        main.wait_in_order_id_visible()

        order_number = main.get_order_id()
        main.close_order_modal()

        main.refresh()
        main.click_order_feed()
        feed = OrderFeedPage(driver)
        assert order_number in feed.get_in_progress_orders()