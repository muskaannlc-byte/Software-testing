\# CUIMS Software Testing Automation Project



\## 1. Project Introduction

The CUIMS Software Testing Automation Project is developed using Python, Selenium WebDriver and Pytest. It automates basic testing of the Chandigarh University Information Management System (CUIMS).



\## 2. Project Objectives

\- Automate homepage testing.

\- Verify student login page elements.

\- Perform basic dashboard page checks.

\- Verify website navigation and accessibility.

\- Generate automated HTML test reports.



\## 3. Technologies Used

\- Python 3.14.3

\- Selenium 4.52.0

\- Pytest 9.2.0

\- Pytest HTML 4.2.0

\- Google Chrome

\- Visual Studio Code / PowerShell



\## 4. Project Structure

\- conftest.py – Selenium WebDriver fixture.

\- test/test\_homepage.py – Homepage test.

\- test/test\_login.py – Login interface test.

\- test/test\_dashboard.py – Dashboard page test.

\- test/test\_navigation.py – Navigation page test.

\- reports/report.html – HTML test report.

\- reports/requirements.txt – Python dependencies.



\## 5. Installation

Install the required packages using:



&#x20;   python -m pip install -r reports/requirements.txt



\## 6. Execute Tests

Run all automated tests using:



&#x20;   python -m pytest test/ -v



\## 7. Generate HTML Report

Generate the HTML testing report using:



&#x20;   python -m pytest test/ -v --html=reports/report.html --self-contained-html



\## 8. Testing Results

The initial test execution completed with four passed tests and zero failed tests.



\## 9. Conclusion

The project demonstrates the use of Selenium WebDriver and Pytest for automating basic CUIMS website checks and generating HTML test reports. Further improvements can include authenticated dashboard testing, invalid login validation and comprehensive navigation testing.



\## 10. Future Scope

\- Add more functional test cases.

\- Improve test coverage.

\- Add cross-browser testing.

\- Integrate automated testing into CI/CD pipelines.



