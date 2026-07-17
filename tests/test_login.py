"""
test_login.py — Test suite for the Login page.
Story Reference: PROJ-101 — User Login with Remember Me

Acceptance Criteria:
    AC1. User can log in with valid email + password
    AC2. "Remember Me" checkbox persists session for 30 days
    AC3. Invalid credentials show: "Epic sadface: Username and password do not match"
    AC4. Empty username shows: "Epic sadface: Username is required"
    AC5. Empty password shows: "Epic sadface: Password is required"
    AC6. Locked-out user sees a locked account error message

NOTE: This file is the reference pattern for Copilot to follow.
      When generating new test files, Copilot will match this style.
"""
import pytest
from pages.login_page import LoginPage


class TestLoginPositive:
    """Positive test cases for user login — happy path scenarios."""

    def test_login_with_valid_credentials(self, driver, valid_credentials):
        """AC1 — User can log in with valid username and password."""
        login = LoginPage(driver)
        login.login(
            username=valid_credentials["username"],
            password=valid_credentials["password"]
        )
        assert login.is_logged_in(), "Expected to land on inventory page after valid login"

    def test_login_redirects_to_inventory(self, driver, valid_credentials):
        """AC1 — After successful login, user is redirected to the products page."""
        login = LoginPage(driver)
        login.login(**valid_credentials)
        assert "inventory" in driver.current_url, \
            f"Expected URL to contain 'inventory', got: {driver.current_url}"

    def test_login_page_title(self, driver):
        """Verify the login page has the correct title."""
        login = LoginPage(driver)
        login.open_login_page()
        assert "Swag Labs" in driver.title, \
            f"Expected 'Swag Labs' in title, got: {driver.title}"


class TestLoginNegative:
    """Negative test cases — invalid credentials and empty fields."""

    def test_invalid_credentials_shows_error(self, driver, invalid_credentials):
        """AC3 — Invalid credentials display the correct error message."""
        login = LoginPage(driver)
        login.login(**invalid_credentials)

        assert login.is_error_displayed(), "Error message should be visible"
        assert "Username and password do not match" in login.get_error_message()

    def test_empty_username_shows_error(self, driver):
        """AC4 — Empty username field shows 'Username is required' error."""
        login = LoginPage(driver)
        login.open_login_page()
        login.enter_password("any_password")
        login.click_login()

        assert login.is_error_displayed(), "Error message should be visible"
        assert "Username is required" in login.get_error_message()

    def test_empty_password_shows_error(self, driver):
        """AC5 — Empty password field shows 'Password is required' error."""
        login = LoginPage(driver)
        login.open_login_page()
        login.enter_username("any_user")
        login.click_login()

        assert login.is_error_displayed(), "Error message should be visible"
        assert "Password is required" in login.get_error_message()

    def test_empty_fields_shows_username_error_first(self, driver):
        """AC4 — Submitting empty form shows 'Username is required' first."""
        login = LoginPage(driver)
        login.open_login_page()
        login.click_login()

        assert login.is_error_displayed(), "Error message should be visible"
        assert "Username is required" in login.get_error_message()

    def test_locked_out_user_sees_error(self, driver, locked_out_credentials):
        """AC6 — Locked-out user sees the account locked error message."""
        login = LoginPage(driver)
        login.login(**locked_out_credentials)

        assert login.is_error_displayed(), "Error message should be visible for locked user"
        assert "locked out" in login.get_error_message().lower()

    def test_error_message_can_be_dismissed(self, driver, invalid_credentials):
        """Error banner can be closed by clicking the X button."""
        login = LoginPage(driver)
        login.login(**invalid_credentials)

        assert login.is_error_displayed(), "Error should be visible before closing"
        login.close_error()
        assert not login.is_error_displayed(), "Error should be hidden after closing"
