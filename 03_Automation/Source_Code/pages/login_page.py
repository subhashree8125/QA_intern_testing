"""
login_page.py
Page Object for the Login screen of the Tichi Web Application.
 
Locator note: the exact data-testid / id attributes used by the live
application were not available prior to writing this suite. The locators
below use common, defensible strategies (name/type attributes, visible
text for buttons and links) and are structured so a single locator can be
swapped out per element after a quick DOM inspection in Chrome DevTools,
without touching any test logic.
"""
 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import LOGIN_URL, DEFAULT_TIMEOUT
 
 
class LoginPage:
 
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input[name='password']")
    EYE_ICON = (By.CSS_SELECTOR, "[data-testid='password-toggle'], .password-toggle, .eye-icon")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(translate(., 'LOGIN', 'login'), 'login')]")
    FORGOT_PASSWORD_LINK = (By.PARTIAL_LINK_TEXT, "Forgot Password")
    SIGNUP_LINK = (By.PARTIAL_LINK_TEXT, "Sign Up")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[role='alert'], .error-message, .field-error")
 
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)
 
    def open(self):
        self.driver.get(LOGIN_URL)
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
 
    def enter_email(self, email):
        field = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT))
        field.clear()
        field.send_keys(email)
 
    def enter_password(self, password):
        field = self.wait.until(EC.element_to_be_clickable(self.PASSWORD_INPUT))
        field.clear()
        field.send_keys(password)
 
    def click_login(self):
        button = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        button.click()
 
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
 
    def toggle_password_visibility(self):
        icon = self.wait.until(EC.element_to_be_clickable(self.EYE_ICON))
        icon.click()
 
    def get_password_field_type(self):
        field = self.driver.find_element(*self.PASSWORD_INPUT)
        return field.get_attribute("type")
 
    def is_error_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return True
        except Exception:
            return False
 
    def click_forgot_password(self):
        link = self.wait.until(EC.element_to_be_clickable(self.FORGOT_PASSWORD_LINK))
        link.click()
 
    def click_signup_link(self):
        link = self.wait.until(EC.element_to_be_clickable(self.SIGNUP_LINK))
        link.click()