
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


def test_homepage(driver):

    driver.set_page_load_timeout(45)

    driver.get("https://uims.cuchd.in/")

    WebDriverWait(driver, 30).until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) in ["interactive", "complete"]
    )

    print("\nPage Title:", driver.title)
    print("Current URL:", driver.current_url)

    assert "Chandigarh University" in driver.title

    assert driver.current_url.startswith("https://")

    print("\nUIMS Homepage Test Passed!")
