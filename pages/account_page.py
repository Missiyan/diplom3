from pages.base_page import BasePage
from locators.account_page_locators import AccountPageLocators
from selenium.webdriver.common.by import By

class AccountPage(BasePage):
    def click_order_history(self):
        self.click(AccountPageLocators.BUTTON_HISTORY_ORDERS)

    def click_logout(self):
        self.click(AccountPageLocators.BUTTON_LOGOUT)

    def get_last_order_from_history(self):
        return self.get_text(AccountPageLocators.LAST_ORDER_FROM_ORDER_HISTORY)