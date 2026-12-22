from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from locators.base_locators import BaseLocators
from selenium.webdriver.common.by import By
import allure

class OrderFeedPage(BasePage):

    def click_order(self):
        self.click_element(OrderFeedPageLocators.ORDER_FROM_ORDER_FEED)

    def get_total_done_all_time(self):
        self.wait_for_page_loaded()
        return int(self.get_text(OrderFeedPageLocators.TEXT_COUNTER_COMPLETED_FOR_ALL_TIME))

    def get_total_done_today(self):
        return int(self.get_text(OrderFeedPageLocators.TEXT_COUNTER_COMPLETED_FOR_TODAY))

    def get_in_progress_orders(self):
        return self.get_text(OrderFeedPageLocators.TEXT_LIST_ON_WORK)

    def check_window_details_order(self):
        return self.get_text(OrderFeedPageLocators.TEXT_COMPOSITION_ORDER)

    def get_order_id(self) -> str:
        return self.get_text(OrderFeedPageLocators.ORDER_ID)

    def is_modal_content_displayed(self) -> bool:
        return self.is_displayed(BaseLocators.MODAL_CONTENT)

    @allure.step("Проверка нахождения заказа в ленте") 
    def is_order_in_feed(self, order_number: str) -> bool:
        orders = self.wait_until_all_elements_located(
            OrderFeedPageLocators.ALL_ORDERS_AT_FEED, timeout=60
        )
        self.scroll_to_element(OrderFeedPageLocators.ALL_ORDERS_AT_FEED)

        normalized_order = (
            order_number.replace("#0", "")
            if isinstance(order_number, str) and order_number.startswith("#0")
            else order_number
        )

        for order in orders:
            order_text = order.text.strip()
            normalized_history = order_text.replace("#0", "")
            if normalized_order == normalized_history:
                return True
        return False