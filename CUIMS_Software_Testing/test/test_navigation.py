
import pytest
from selenium.webdriver.common.by import By


def test_all_login_destinations(driver):

    driver.get("https://uims.cuchd.in/")

    # Detect the UIMS certificate warning
    if driver.title == "Privacy error":
        pytest.skip(
            "Navigation test skipped because "
            "the UIMS SSL certificate is not trusted."
        )

    login_links = driver.find_elements(
        By.LINK_TEXT, "Login Now"
    )

    assert len(login_links) >= 4, (
        "Expected four Login Now links on UIMS homepage."
    )

    expected_urls = [
        "https://students.cuchd.in/",
        "https://lms.cuchd.in/",
        "https://staff.cuchd.in/",
        "https://admissions.cuchd.in/"
    ]

    actual_urls = [
        link.get_attribute("href")
        for link in login_links
    ]

    for url in expected_urls:
        assert url in actual_urls, (
            f"Login destination not found: {url}"
        )

    print("\nAll four login destinations verified!")
