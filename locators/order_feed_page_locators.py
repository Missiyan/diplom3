from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    TEXT_ORDER_FEED = (By.XPATH, ".//*[text()='Лента заказов']")
    ORDER_FROM_ORDER_FEED = (By.XPATH, ".//p[@class='text text_type_digits-default']")
    TEXT_COMPOSITION_ORDER = (By.XPATH, ".//p[@class='text text_type_main-medium mb-8']")
    TEXT_COUNTER_COMPLETED_FOR_ALL_TIME = (By.XPATH, "(.//p[@class='OrderFeed_number__2MbrQ text text_type_digits-large'])[1]")
    TEXT_COUNTER_COMPLETED_FOR_TODAY = (By.XPATH, "(.//p[@class='OrderFeed_number__2MbrQ text text_type_digits-large'])[2]")
    TEXT_LIST_ON_WORK = (
        By.XPATH,
        ".//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li[last()]",
    )
    ORDER_ID = ".//p[contains(@class, 'text text_type_digits-default') and contains(text(), '{order_id}')]"
    ALL_ORDERS_AT_FEED = (
        By.XPATH,
        "//div[contains(@class, 'OrderHistory_textBox')]//p[contains(@class, 'text_type_digits-default')]"
    )