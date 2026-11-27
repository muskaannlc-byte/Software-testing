
import pytest
import os
from selenium import webdriver


@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    if hasattr(request.node, "rep_call"):
        if request.node.rep_call.failed:
            os.makedirs("test/screenshots", exist_ok=True)

            screenshot_path = os.path.join(
                "test/screenshots",
                request.node.name + "_failed.png"
            )

            driver.save_screenshot(screenshot_path)
            print(f"Screenshot saved: {screenshot_path}")

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)

