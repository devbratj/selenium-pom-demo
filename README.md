# Selenium Page Object Model (POM) Demo Repo

This repository serves as a boilerplate/starter project for the **GitHub Copilot for Automation Testers** class. It contains pre-configured test fixtures, base classes, and reference patterns designed to teach students how to write tests, create documentation, review PRs, and generate reports using AI.

## 📁 Repository Structure

- `pages/`: Page Object classes (e.g. `base_page.py`, `login_page.py`).
- `tests/`: Selenium test suites and configuration (`conftest.py`, `test_login.py`).
- `docs/`: Holds test cases, plans, and automation checklists generated during class.
- `reports/`: Target folder for test execution reports.
- `test-results/`: Contains a sample pytest JSON report used to simulate bug/issue generation.

## 🛠️ Setup Instructions

### 1. Set Up Environment

Create a virtual environment and install the required dependencies:

```powershell
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 2. Configure MCP (Optional)
This repository is ready to be parsed by your local/global GitHub Copilot configuration. Add this folder path to your global `mcp.json` `filesystem` server configuration for Agent Mode context.

## 🧪 Running Tests

Run the test suite using pytest:

```powershell
# Run tests headlessly
pytest --headless

# Run tests in a specific browser
pytest --browser firefox
```
