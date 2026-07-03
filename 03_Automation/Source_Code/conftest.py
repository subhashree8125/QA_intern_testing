"""
conftest.py
Shared pytest fixtures: browser lifecycle management and a fresh test
account provisioned once per test session via the real Signup flow.
"""
 
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
 
from pages.signup_page import SignupPage
from config import BROWSER
 
 
@pytest.fixture(scope="function")
def driver():
    """Fresh Chrome instance per test to keep sessions/cookies isolated."""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    drv = webdriver.Chrome(service=service, options=options)
    yield drv
    drv.quit()
 
 
@pytest.fixture(scope="session")
def test_account():
    """
    Creates one valid account for the whole test session via the real
    Signup flow, since the assignment provides no existing credentials.
    A timestamp suffix keeps the email unique across repeated runs.
    """
    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service)
 
    email = f"qa.auto.{int(time.time())}@tichi.com"
    password = "Tichi@Auto25"
 
    signup_page = SignupPage(drv)
    signup_page.open()
    signup_page.sign_up(email, password)
    time.sleep(2)  # allow account-creation request to complete before the session continues
 
    drv.quit()
    return {"email": email, "password": password}