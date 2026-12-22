from selenium.webdriver.common.by import By

class AccountPageLocators:
    BUTTON_PROFILE = (By.XPATH, "//a[text()='Профиль']")
    BUTTON_HISTORY_ORDERS = (By.XPATH, "//a[text()='История заказов']")
    BUTTON_LOGOUT = (By.CSS_SELECTOR, "button.Account_button__14Yp3")
    LAST_ORDER_FROM_ORDER_HISTORY = (By.XPATH, "(.//p[@class='text text_type_digits-default'])[last()]")
    ORDER_HISTORY_LIST = (
        By.XPATH,
        "//div[contains(@class, 'OrderHistory_textBox')]//p[contains(@class, 'text_type_digits-default')]"
    )