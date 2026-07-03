"""
config.py
Central configuration values for the Login automation suite.
Kept separate from test logic so environment/browser changes do not
require touching the test files themselves.
"""
 
BASE_URL = "https://tichi-app-webapp-stage.web.app"
LOGIN_URL = f"{BASE_URL}/login"
SIGNUP_URL = f"{BASE_URL}/signup"
 
DEFAULT_TIMEOUT = 10  # seconds, used for explicit waits across all page objects
BROWSER = "chrome"