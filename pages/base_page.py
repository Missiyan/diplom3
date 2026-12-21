from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
from data import LOCAL_STORAGE_ACCESS_TOKEN, LOCAL_STORAGE_REFRESH_TOKEN, URL_API_LOGIN
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from seletools.actions import drag_and_drop
from locators.base_locators import BaseLocators

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_overlay_to_disappear(self):
        self.wait.until(
            EC.invisibility_of_element_located(BaseLocators.MODAL_OVERLAY)
        )

    def click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def get_text(self, locator):
        return self.find(locator).text

    def is_displayed(self, locator):
        return self.find(locator).is_displayed()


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
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_page_loaded(self, timeout=15):
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")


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
        data = self._api_login(email, password)
        self.set_local_storage(LOCAL_STORAGE_ACCESS_TOKEN, data["accessToken"])
        self.set_local_storage(LOCAL_STORAGE_REFRESH_TOKEN, data["refreshToken"])
        self.refresh()
        self.wait_for_page_loaded()

    def _api_login(self, email, password) -> dict:
        response = requests.post(
            URL_API_LOGIN,
            json={"email": email, "password": password},
        )
        assert response.status_code == 200, f"API-логин не прошёл: {response.text}"
        return response.json()

    def wait_until_url_contains(self, text, timeout=10):
        self.wait.until(EC.url_contains(text))

    def open(self, url: str):
        self.driver.get(url)

    def refresh(self):
        self.driver.refresh()

    def move_to_element_and_click(self, locator):
        element = self.find(locator)
        ActionChains(self.driver).move_to_element(element).click().perform()

    def drag_and_drop(self, source_locator, target_locator):
        source = self.find(source_locator)
        target = self.find(target_locator)
        drag_and_drop(self.driver, source, target)

    def wait_until_all_elements_located(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    def scroll_to_element(self, locator):
        element = self.find(locator)
        self.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def execute_script(self, script: str, *args):
        return self.driver.execute_script(script, *args)

    def locator_with_param(self, locator, **kwargs):
        by, value = locator
        return (by, value.format(**kwargs))

