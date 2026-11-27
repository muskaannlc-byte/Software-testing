
import pytest
from selenium import webdriver


@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()
    options.page_load_strategy = "eager"

    browser = webdriver.Chrome(options=options)

    browser.maximize_window()

    yield browser

    try:
        browser.quit()
    except Exception:
        pass
