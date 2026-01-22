from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    # --- Locators ---
    # Trang Giỏ hàng
    _CHECKOUT_BTN = (By.ID, "checkout")
    
    # Trang Nhập thông tin
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _ZIP_CODE = (By.ID, "postal-code")
    _CONTINUE_BTN = (By.ID, "continue")
    
    # Trang Overview
    _FINISH_BTN = (By.ID, "finish")
    
    # Trang Hoàn tất (Verify)
    _SUCCESS_HEADER = (By.CLASS_NAME, "complete-header")
    _SUCCESS_TEXT = (By.CLASS_NAME, "complete-text")

    # --- Actions ---
    def click_checkout(self):
        self.click(self._CHECKOUT_BTN)

    def enter_checkout_info(self, firstname, lastname, zipcode):
        self.send_keys(self._FIRST_NAME, firstname)
        self.send_keys(self._LAST_NAME, lastname)
        self.send_keys(self._ZIP_CODE, zipcode)

    def click_continue(self):
        self.click(self._CONTINUE_BTN)

    def click_finish(self):
        self.click(self._FINISH_BTN)

    def get_success_message(self):
        """Trả về tuple gồm (header, text body) để assert"""
        header = self.get_text(self._SUCCESS_HEADER)
        body = self.get_text(self._SUCCESS_TEXT)
        return header, body