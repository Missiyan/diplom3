from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators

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