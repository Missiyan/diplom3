from pages.base_page import BasePage
from locators.account_page_locators import AccountPageLocators
from selenium.webdriver.common.by import By
import allure

class AccountPage(BasePage):
    def click_order_history(self):
        self.click(AccountPageLocators.BUTTON_HISTORY_ORDERS)

    def click_logout(self):
        self.click(AccountPageLocators.BUTTON_LOGOUT)

    def get_last_order_from_history(self):
        return self.get_text(AccountPageLocators.LAST_ORDER_FROM_ORDER_HISTORY)

    def is_account_page_opened(self) -> bool:
        return "account" in self.get_current_url()

    def is_order_history_opened(self) -> bool:
        return "order-history" in self.get_current_url()

    @allure.step("Проверка нахождения заказа в истории")
    def is_order_in_history(self, order_number: str) -> bool:
        orders = self.wait_until_all_elements_located(
            AccountPageLocators.ORDER_HISTORY_LIST, timeout=20
        )
        self.scroll_to_element(AccountPageLocators.ORDER_HISTORY_LIST)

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
