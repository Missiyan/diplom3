from pages.base_page import BasePage
from locators.base_locators import BaseLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from seletools.actions import drag_and_drop
from data import TEXT_COLLECT_BURGER, URL_HOME

class MainPage(BasePage):
    def click_constructor(self):
        self.wait_for_page_loaded()
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.wait_for_page_loaded()
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    def click_personal_account(self):
        self.wait_for_page_loaded()
        self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    def click_ingredient(self, index=1):
        self.wait_for_page_loaded()
        self.wait_until_invisible(MainPageLocators.MODAL_OVERLAY)
        locator = self.locator_with_param(MainPageLocators.BURGER_INGREDIENT, index=index)
        self.click(locator)

    def close_ingredient_details(self):
        self.wait_for_page_loaded()
        self.move_to_element_and_click(MainPageLocators.BUTTON_CLOSE_INGREDIENT_DETAILS)
        self.wait_until_invisible(MainPageLocators.MODAL_OVERLAY)

    def get_ingredient_counter(self, index=1):
        locator = self.locator_with_param(MainPageLocators.INGREDIENT_COUNTER, index=index)
        return int(self.get_text(locator))

    def click_place_order(self):
        self.wait_for_page_loaded()
        self.click(MainPageLocators.BUTTON_PLACE_ORDER)

    def get_order_id(self):
        return self.get_text(MainPageLocators.TEXT_IN_ORDER_ID)

    def close_order_modal(self):
        self.wait_for_page_loaded()
        self.click(MainPageLocators.BUTTON_CLOSE_ORDER_ID)

    def drag_ingredient_to_order(self, index=1):
        source = self.locator_with_param(MainPageLocators.BURGER_INGREDIENT, index=index)
        self.drag_and_drop(source, MainPageLocators.DROP_ZONE_CONSTRUCTOR)

    def is_constructor_text_displayed(self) -> bool:
        return self.get_text(MainPageLocators.TEXT_COLLECT_BURGER) == TEXT_COLLECT_BURGER

    def is_order_feed_opened(self) -> bool:
        return self.is_displayed(MainPageLocators.TEXT_ORDER_FEED)

    def is_ingredient_modal_opened(self) -> bool:
        return self.is_displayed(MainPageLocators.TEXT_INGREDIENT_DETAILS)

    def is_ingredient_modal_closed(self) -> bool:
        return not self.is_displayed(MainPageLocators.TEXT_INGREDIENT_DETAILS)

    def wait_order_id_visible(self):
        self.wait_until_visible(MainPageLocators.TEXT_ORDER_ID)

    def is_order_id_displayed(self) -> bool:
        return self.is_displayed(MainPageLocators.TEXT_ORDER_ID)

    def wait_in_order_id_visible(self):
        self.wait_until_visible(MainPageLocators.TEXT_IN_ORDER_ID)

    def is_user_logged_in(self) -> bool:
        return "login" not in self.get_current_url()

    def wait_ingredient_modal_opened(self):
        self.wait_until_visible(MainPageLocators.TEXT_INGREDIENT_DETAILS)

    def open_home(self):
        self.open(URL_HOME)

    def xpath(self, value: str):
        return (By.XPATH, value)
