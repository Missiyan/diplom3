from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from seletools.actions import drag_and_drop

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
        locator = (By.XPATH, MainPageLocators.BURGER_INGREDIENT.format(index=index))
        self.click(locator)

    def close_ingredient_details(self):
        self.wait_for_page_loaded()
        element = self.find(MainPageLocators.BUTTON_CLOSE_INGREDIENT_DETAILS)
        ActionChains(self.driver).move_to_element(element).click().perform() 
        self.wait_until_invisible(MainPageLocators.MODAL_OVERLAY)

    def get_ingredient_counter(self, index=1):
        locator = (By.XPATH, MainPageLocators.INGREDIENT_COUNTER.format(index=index))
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
        source = self.find((By.XPATH, MainPageLocators.BURGER_INGREDIENT.format(index=index)))
        target = self.find(MainPageLocators.DROP_ZONE_CONSTRUCTOR)
        drag_and_drop(self.driver, source, target)
