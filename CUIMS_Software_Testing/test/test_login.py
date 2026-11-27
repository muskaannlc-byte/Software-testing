
def test_login_page(driver):

    import os
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    driver.get("https://students.cuchd.in/")

    wait = WebDriverWait(driver, 30)

    user_id = wait.until(
        EC.presence_of_element_located((By.ID, "txtUserId"))
    )

    next_button = wait.until(
        EC.presence_of_element_located((By.ID, "btnNext"))
    )

    os.makedirs("test/screenshots", exist_ok=True)
    driver.save_screenshot("test/screenshots/cuims_login.png")

    assert user_id.is_displayed()
    assert next_button.is_displayed()

    print("\nCUIMS Login Page Test Passed")
    print("User ID field: Available")
    print("Next button: Available")


def test_empty_login_validation(driver):

    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    driver.get("https://students.cuchd.in/")

    wait = WebDriverWait(driver, 30)

    next_button = wait.until(
        EC.element_to_be_clickable((By.ID, "btnNext"))
    )

    next_button.click()

    alert = wait.until(EC.alert_is_present())

    alert_message = alert.text

    print("\nEmpty Login Validation Test")
    print("Alert Message:", alert_message)

    assert "Enter User Id" in alert_message

    alert.accept()

    print("Empty User ID Validation: PASSED")
