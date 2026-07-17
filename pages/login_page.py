"""
Login Page Object Model.
Covers the login form for the demo e-commerce application.
Story Reference: PROJ-101 — User Login with Remember Me
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for the Login page."""

    URL = "https://www.saucedemo.com/"

    # ── Locators ─────────────────────────────────────────────────────────────
    USERNAME_INPUT    = (By.ID, "user-name")
    PASSWORD_INPUT    = (By.ID, "password")
    LOGIN_BUTTON      = (By.ID, "login-button")
    REMEMBER_ME_CB    = (By.ID, "remember-me")
    ERROR_MESSAGE     = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE_BTN   = (By.CSS_SELECTOR, ".error-button")

    # ── Actions ───────────────────────────────────────────────────────────────

    def open_login_page(self):
        """Navigate to the login page."""
        self.open(self.URL)

    def enter_username(self, username: str):
        """Type into the username field."""
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        """Type into the password field."""
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        """Click the Login button."""
        self.click(self.LOGIN_BUTTON)

    def check_remember_me(self):
        """Check the Remember Me checkbox if not already checked."""
        cb = self.find(self.REMEMBER_ME_CB)
        if not cb.is_selected():
            cb.click()

    def login(self, username: str, password: str, remember_me: bool = False):
        """
        Full login flow helper.
        Args:
            username: The username to enter.
            password: The password to enter.
            remember_me: Whether to check the Remember Me checkbox.
        """
        self.open_login_page()
        self.enter_username(username)
        self.enter_password(password)
        if remember_me:
            self.check_remember_me()
        self.click_login()

    # ── Getters ───────────────────────────────────────────────────────────────

    def get_error_message(self) -> str:
        """Return the text of the error message banner."""
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Return True if the error message is visible."""
        return self.is_visible(self.ERROR_MESSAGE)

    def is_logged_in(self) -> bool:
        """Return True if login was successful (URL changed to inventory)."""
        try:
            self.wait_for_url_contains("inventory")
            return True
        except Exception:
            return False

    def close_error(self):
        """Click the X button to dismiss the error message."""
        self.click(self.ERROR_CLOSE_BTN)
