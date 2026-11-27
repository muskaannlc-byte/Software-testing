
import socket
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException


def test_dashboard_page(driver):

    driver.get("https://uims.cuchd.in/")

    wait = WebDriverWait(driver, 20)

    # Check whether Chrome displays a certificate warning
    if driver.title == "Privacy error":
        pytest.skip(
            "UIMS website certificate is not trusted. "
            "Website administrator needs to investigate SSL."
        )

    assert (
        "Chandigarh University Information Management System"
        in driver.title
    )

    page_text = wait.until(
        EC.visibility_of_element_located(
            (By.TAG_NAME, "body")
        )
    ).text

    assert "Student/Parent Login" in page_text
    assert "LMS Login" in page_text
    assert "Staff Login" in page_text
    assert "Admission Login" in page_text

    print("\nUIMS Dashboard Homepage Test Passed!")


def test_student_dashboard_manual_login():

    # Check whether Chrome debugging is running
    try:
        connection = socket.create_connection(
            ("127.0.0.1", 9222),
            timeout=2
        )
        connection.close()

    except OSError:
        pytest.skip(
            "Chrome debugging session not found. "
            "Open Chrome with remote debugging on port 9222 "
            "and log in to CUIMS first."
        )

    options = webdriver.ChromeOptions()
    options.debugger_address = "127.0.0.1:9222"

    driver = None

    try:
        driver = webdriver.Chrome(options=options)

        wait = WebDriverWait(driver, 20)

        wait.until(
            EC.url_contains("StudentHome.aspx")
        )

        page_text = wait.until(
            EC.visibility_of_element_located(
                (By.TAG_NAME, "body")
            )
        ).text

        assert "Academics" in page_text
        assert "Accounts" in page_text
        assert "Announcements" in page_text
        assert "My Course & Attendance" in page_text

        print("\nStudent Dashboard Verification Passed!")

    except WebDriverException as error:
        pytest.fail(
            f"Unable to connect to the CUIMS Chrome session: {error}"
        )

    finally:
        if driver is not None:
            driver.quit()

