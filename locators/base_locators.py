from selenium.webdriver.common.by import By

class BaseLocators:
    MODAL_CONTENT = (By.XPATH, "//div[contains(@class, 'Modal_modal__content')]")
    MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")
