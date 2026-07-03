# Tichi Login Automation Suite

This folder contains the automated regression suite for the Login module of the Tichi Web Application, built with Selenium Webdriver and pytest.

## Folder Structure
```
tichi-login-automation/
├── config.py          # Centralized URL and timeout configurations
├── conftest.py        # browser lifecycle fixtures and setup_account fixture
├── requirements.txt   # Required Python libraries
├── pages/             # Page Object Pattern classes
│   ├── __init__.py
│   ├── login_page.py
│   └── signup_page.py
└── test_login.py      # Assertion tests mapped to manual cases
```

## Setup Instructions
1. **Python Installation:** Install Python 3.11 or later.
2. **Environment Setup:** 
   - Create a virtual environment:
     ```bash
     python -m venv venv
     ```
   - Activate the virtual environment:
     - On Windows (PowerShell): `.\venv\Scripts\Activate.ps1`
     - On macOS/Linux: `source venv/bin/activate`
3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Execution Steps:**
   - Run the suite:
     ```bash
     pytest test_login.py -v
     ```
   - Generate HTML execution report:
     ```bash
     pytest test_login.py -v --html=report.html --self-contained-html
     ```
