"""
test_login.py
Automated regression suite for the Login module, traceable to the manual
test cases documented in Section 6.1 of this document (TICHI-LGN-XXX).
"""
 
import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
 
 
class TestLogin:
 
    def test_lgn_001_valid_login_succeeds(self, driver, test_account):
        """Positive: login succeeds with valid, freshly provisioned credentials."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(test_account["email"], test_account["password"])
        assert "login" not in driver.current_url.lower(), \
            "Expected redirect away from /login after successful authentication"
 
    @pytest.mark.parametrize("bad_email", [
        "qauser#tichi.com",     # missing @
        "qa@@tichi.com",        # double @
        "qauser@tichi",         # missing top-level domain
        "qa..user@tichi.com",   # consecutive dots
    ])
    def test_lgn_002_malformed_email_rejected(self, driver, test_account, bad_email):
        """Negative: regression check for defect TICHI-BUG-001."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(bad_email, test_account["password"])
        assert "login" in driver.current_url.lower(), \
            f"Malformed email '{bad_email}' should have been rejected, but login proceeded"
 
    def test_lgn_003_incorrect_password_rejected(self, driver, test_account):
        """Negative: correct email, wrong password."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(test_account["email"], "WrongPassword1!")
        assert login_page.is_error_displayed(), "Expected an inline error for incorrect password"
 
    def test_lgn_004_blank_fields_blocked(self, driver):
        """Negative: both fields blank."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_login()
        assert "login" in driver.current_url.lower()
 
    def test_lgn_009_password_visibility_toggle(self, driver, test_account):
        """UI: eye icon toggles masked/plain-text password."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.enter_password(test_account["password"])
        assert login_page.get_password_field_type() == "password"
 
        login_page.toggle_password_visibility()
        assert login_page.get_password_field_type() == "text"
 
        login_page.toggle_password_visibility()
        assert login_page.get_password_field_type() == "password"
 
    def test_lgn_011_sql_injection_rejected(self, driver):
        """Security: SQL injection payload in the email field must not authenticate."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("' OR '1'='1'--", "anyvalue123")
        assert "login" in driver.current_url.lower()
 
    def test_lgn_018_forgot_password_navigation(self, driver):
        """Navigation: Forgot Password link routes correctly."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_forgot_password()
        assert "forgot" in driver.current_url.lower() or "reset" in driver.current_url.lower()
 
    def test_lgn_019_signup_link_navigation(self, driver):
        """Navigation: Signup link routes correctly."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_signup_link()
        assert "signup" in driver.current_url.lower() or "register" in driver.current_url.lower()