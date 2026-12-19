from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
from data import LOCAL_STORAGE_ACCESS_TOKEN, LOCAL_STORAGE_REFRESH_TOKEN, URL_API_LOGIN
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_overlay_to_disappear(self):
        overlay = (
            By.XPATH,
            "//div[contains(@class, 'Modal_modal_overlay')]"
        )

        self.wait.until(
            EC.invisibility_of_element_located(overlay)
        )

    def click(self, locator):
        self.wait_for_overlay_to_disappear()

        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator):
        return self.find(locator).is_displayed()

    def find_element_webdriverwait(self, locator):
        return self.find(locator)

    def click_element(self, locator):
        element = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def wait_until_invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))
    
    def wait_until_visible(self, locator, timeout=10):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_page_loaded(self, timeout=15):
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def get_actually_text(self, locator):
        return self.find(locator).text

    def set_local_storage(self, key, value):
        self.driver.execute_script(f"window.localStorage.setItem('{key}', '{value}');")

    def get_current_url(self):
        return self.driver.current_url

    def clear_browser_data(self):
        self.driver.delete_all_cookies()
        self.driver.execute_script("window.localStorage.clear();")
        self.driver.execute_script("window.sessionStorage.clear();")

    def login_via_api(self, email, password):
        self.clear_browser_data()
        response = requests.post(
            URL_API_LOGIN,
            json={"email": email, "password": password},
        )
        assert response.status_code == 200, f"API-логин не прошёл: {response.text}"
        token = response.json()["accessToken"]
        refresh_token = response.json()["refreshToken"]

        self.set_local_storage(LOCAL_STORAGE_ACCESS_TOKEN, token)
        self.set_local_storage(LOCAL_STORAGE_REFRESH_TOKEN, refresh_token)
        self.driver.refresh()
        self.wait_for_page_loaded()

    def wait_until_url_contains(self, text, timeout=10):
        self.wait.until(EC.url_contains(text))

