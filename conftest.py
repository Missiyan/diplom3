import pytest
from pages.main_page import MainPage
from helpers.api_client import create_user_api, delete_user_api
from helpers.user_generator import generate_email
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from data import URL_HOME

def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome", choices=["chrome", "firefox"])

@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)

    driver.maximize_window()
    driver.get(URL_HOME)
    WebDriverWait(driver, 15).until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) == "complete"
    )
    yield driver

    try:
        driver.delete_all_cookies()
        driver.execute_script("window.localStorage.clear();")
    except Exception:
        pass
    finally:
        driver.quit()

@pytest.fixture
def user_data():
    email = generate_email()
    password = "password123"
    name = "Test User"
    response = create_user_api(email, password, name)
    assert response.status_code == 200, f"Не удалось создать: {response.text}"
    yield {"email": email, "password": password, "name": name}
    try:
        delete_user_api(email, password)
    except Exception:
        pass


@pytest.fixture
def opened_ingredient_modal(driver):
    main = MainPage(driver)
    main.click_ingredient()
    main.wait_ingredient_modal_opened()
    return main

@pytest.fixture
def logged_in_main_page(driver, user_data):
    main = MainPage(driver)
    main.open_home()
    main.login_via_api(user_data["email"], user_data["password"])
    return main