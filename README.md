# ParaBank Automation Framework

Automation project built with **Python**, **Selenium**, **Pytest**, and **Requests** to validate key UI and API flows of the ParaBank demo application.

## Objective

This project was created to demonstrate hands-on experience in:

- UI test automation with Selenium
- Python-based test framework design
- Page Object Model (POM)
- Test data management with fixtures
- API testing with Requests
- Functional validation of public and authenticated flows

The goal was not to automate the entire application, but to select representative test cases that show technical judgment, framework structure, and understanding of critical system behaviors.

---

## Tech Stack

- Python
- Selenium
- Pytest
- Requests
- webdriver-manager

---

## Project Structure

```text
parabank-automation/
│
├── config/
├── fixtures/
├── pages/
├── test/
│   ├── api/
│   └── ui/
├── utils/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md

## Framework Design

The project follows a **Page Object Model (POM)** architecture to separate test logic from UI interaction logic.

- `BasePage` contains reusable browser actions and wait logic
- `LandingPage` models public navigation elements
- `LoginPage` handles authentication interactions
- `HomePage` represents the authenticated area and account-related functionality

Test data is externalized using JSON fixtures to keep tests clean and maintainable.

---

## Covered Scenarios

### UI Testing
- Valid login
- Public left menu validation
- Public navigation to About Us
- Access to Transfer Funds without login and validation of current system behavior
- Authenticated account overview validation
- Account list display validation
- Navigation to account details

### API Testing
- API smoke test
- Customer endpoint content validation
- Non-existing customer negative scenario

---

## Notes About the Application Under Test

ParaBank is a demo application and some behaviors are not fully consistent from a QA perspective.

Examples:
- Some public banking links expose technical/XML responses instead of redirecting through a protected UI flow
- One invalid login scenario was analyzed but not kept in the final automated suite due to inconsistent behavior in the demo, which could introduce flakiness

These findings were intentionally considered as part of the testing strategy.

---

## How to Run the Project

### 1. Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate

### 2. Install dependencies

```bash
pip install -r requirements.txt

### 3. Run all tests

```bash pytest -v