# QA Technical Assignment Submission

This folder contains the complete, restructured QA Intern Technical Assignment deliverables for Tichi Web Application (Authentication Module - Login, Signup & Forgot Password flows).

## Folder Structure
```
QA_Intern_Technical_Assignment/
│
├── README.md                      # Project overview and delivery guide
├── Submission_Checklist.docx      # Document checklist & verification
│
├── 01_Test_Case_Document/
│      └── Test_Case_Document.docx  # Manual functional & validation test script suite (80 cases)
│
├── 02_Defect_Report/
│      └── Defect_Report.docx       # Professional defect log with severity & reproduction steps
│
├── 03_Automation/
│      ├── Source_Code/             # Page Object Pattern Selenium pytest test project
│      │      ├── config.py
│      │      ├── conftest.py
│      │      ├── pages/
│      │      │      ├── __init__.py
│      │      │      ├── login_page.py
│      │      │      └── signup_page.py
│      │      ├── test_login.py
│      │      ├── requirements.txt
│      │      ├── README.md
│      │      └── screenshots/
│      │
│      ├── Execution_Report/
│      │      └── Automation_Execution_Report.docx  # Selenium test run metrics & execution screenshots
│      │
│      └── Test_Data/
│             └── testdata.xlsx     # Data-driven test sheets for automation regression
│
├── 04_Screenshots/                 # Visual test evidences
│      ├── Login_Page.png
│      ├── Signup_Page.png
│      ├── Failed_Login.png
│      └── Bug_Screenshot.png
│
└── 05_Supporting_Documents/
       ├── Environment_Details.docx  # Environmental setups & URL details
       └── Supporting_Documents.docx # Usability, exploratory notes & browser compatibility reports
```

## Deliverables Summary

### 1. Manual Test Suite (`01_Test_Case_Document/`)
- Mapped to **Tichi App Authentication flow (Stage)**.
- Covers positive, validation, boundary, negative, and usability scenarios.
- Includes **80 manual test cases** (30 Login, 30 Signup, 20 Forgot Password).

### 2. Defect Log (`02_Defect_Report/`)
- Professional defect report catalog containing **4 bugs** (location timeouts, missing input filters, invalid submission triggers, etc.).
- Complete with Title, Severity, Priority, Steps to Reproduce, Expected vs. Actual Results, and attachments.

### 3. Selenium Web Automation (`03_Automation/`)
- Structured under the **Page Object Model (POM)** pattern.
- Python 3.11 with Selenium and Pytest framework.
- Executes **8 automated regression flows** including field validations and security injections.
- Includes a dedicated data-driven Excel file (`testdata.xlsx`) and execution report.

## How to Run Automation
1. Navigate to the automation source folder:
   ```bash
   cd 03_Automation/Source_Code
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run tests:
   ```bash
   pytest test_login.py -v
   ```

## Submission Details
- **Candidate Name:** Subhashree R
- **Date:** July 03, 2026
- **Status:** Complete & Ready for Review
