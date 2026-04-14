import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

@pytest.fixture(scope="function")
def driver():
    browser = os.getenv("BROWSER", "chrome")

    if browser == "firefox":
        options = FirefoxOptions()
        if HEADLESS:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture
def base_url():
    return BASE_URL