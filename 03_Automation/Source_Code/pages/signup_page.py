"""
signup_page.py
Page Object for the Signup screen. Used by the pytest fixture in
conftest.py to provision a fresh test account before the Login suite runs,
since no credentials are provided for this environment.
"""
 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import SIGNUP_URL, DEFAULT_TIMEOUT
 
 
class SignupPage:
 
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input[name='password']")
    SIGNUP_BUTTON = (By.XPATH, "//button[contains(translate(., 'SIGNUP', 'signup'), 'sign up') "
                                "or contains(translate(., 'SIGNUP', 'signup'), 'signup')]")
 
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)
 
    def open(self):
        self.driver.get(SIGNUP_URL)
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
 
    def sign_up(self, email, password):
        email_field = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT))
        email_field.clear()
        email_field.send_keys(email)
 
        password_field = self.driver.find_element(*self.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)
 
        self.driver.find_element(*self.SIGNUP_BUTTON).click()