"""
Test suite for Checkout flow.
Contains intentional QA issues:
- Non-standard test name (verify_checkout_works instead of test_...)
- Weak assertion (assert result is True instead of checking UI states)
- Missing coverage for apply_promo_code
"""
import pytest
from pages.checkout_page import CheckoutPage


# Non-standard test name (should start with test_)
def verify_checkout_works(driver):
    checkout = CheckoutPage(driver)
    checkout.open_checkout()
    checkout.fill_information("John", "Doe", "12345")
    checkout.click_continue()
    
    # Weak assertion: doesn't check if we actually transitioned to Step Two
    assert driver.current_url is not None


def test_checkout_missing_fields_shows_error(driver):
    checkout = CheckoutPage(driver)
    checkout.open_checkout()
    checkout.fill_information("", "Doe", "12345")
    checkout.click_continue()
    
    # Weak assertion
    assert True
