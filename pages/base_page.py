"""
Base Page Object Model class.
All page objects should inherit from this class.
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Base class for all Page Objects. Provides common Selenium helpers."""

    DEFAULT_TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    # ── Navigation ──────────────────────────────────────────────────────────

    def open(self, url: str):
        """Navigate to a URL."""
        self.driver.get(url)

    def get_title(self) -> str:
        """Return the current page title."""
        return self.driver.title

    def get_current_url(self) -> str:
        """Return the current URL."""
        return self.driver.current_url

    # ── Element interactions ─────────────────────────────────────────────────

    def find(self, locator):
        """Wait for element to be visible and return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        """Wait for element to be clickable and click it."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text: str):
        """Clear the field and type text."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        """Return the visible text of an element."""
        return self.find(locator).text

    def is_visible(self, locator) -> bool:
        """Return True if element is visible, False otherwise."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator) -> bool:
        """Return True if element is present in DOM."""
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # ── Assertions helpers ───────────────────────────────────────────────────

    def wait_for_url_contains(self, partial_url: str):
        """Wait until the current URL contains a given string."""
        self.wait.until(EC.url_contains(partial_url))

    def wait_for_title_contains(self, partial_title: str):
        """Wait until the page title contains a given string."""
        self.wait.until(EC.title_contains(partial_title))
