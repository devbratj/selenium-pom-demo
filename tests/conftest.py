"""
conftest.py — Shared pytest fixtures for the selenium-pom-demo project.
Provides browser setup/teardown and configuration hooks.
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


# ── CLI options ───────────────────────────────────────────────────────────────

def pytest_addoption(parser):
    """Add custom CLI options to pytest."""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests on: chrome | firefox (default: chrome)"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )


# ── Browser fixture ───────────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def driver(request):
    """
    Provide a Selenium WebDriver instance for each test.
    Automatically quits the browser after each test.

    Usage:
        def test_example(driver):
            driver.get("https://example.com")
    """
    browser  = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        web_driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        web_driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )

    else:
        raise ValueError(f"Unsupported browser: '{browser}'. Use 'chrome' or 'firefox'.")

    web_driver.implicitly_wait(5)
    web_driver.maximize_window()

    yield web_driver

    web_driver.quit()


# ── Test data fixtures ────────────────────────────────────────────────────────

@pytest.fixture
def valid_credentials():
    """Return valid login credentials for the demo site."""
    return {
        "username": "standard_user",
        "password": "secret_sauce"
    }


@pytest.fixture
def locked_out_credentials():
    """Return credentials for a locked-out user."""
    return {
        "username": "locked_out_user",
        "password": "secret_sauce"
    }


@pytest.fixture
def invalid_credentials():
    """Return invalid login credentials."""
    return {
        "username": "invalid_user",
        "password": "wrong_password"
    }
