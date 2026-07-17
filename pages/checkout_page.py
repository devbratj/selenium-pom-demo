"""
Checkout Page Object Model.
 intentional QA issues:
 - Hardcoded staging URL inside the class
 - apply_promo_code method has no test coverage in the test suite
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Hardcoded staging environment URL (Bad Practice)
    CHECKOUT_URL = "https://staging-env.saucedemo.com/checkout-step-one.html"

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT  = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON  = (By.ID, "continue")
    PROMO_INPUT      = (By.ID, "promo-code")
    PROMO_APPLY_BTN  = (By.ID, "apply-promo")

    def open_checkout(self):
        # Using hardcoded URL instead of base_url configuration
        self.driver.get(self.CHECKOUT_URL)

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def apply_promo_code(self, code: str):
        """
        Applies a promotional discount code.
        NOTE: This method has no test coverage in test_checkout.py!
        """
        self.type_text(self.PROMO_INPUT, code)
        self.click(self.PROMO_APPLY_BTN)
