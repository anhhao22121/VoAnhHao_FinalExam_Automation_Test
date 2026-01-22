from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # --- LOCATORS ---
    _USERNAME_INPUT = (By.ID, "user-name")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BTN = (By.ID, "login-button")
    _ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")
    _APP_LOGO = (By.CLASS_NAME, "app_logo")

    # --- ACTIONS ---
    def login(self, username, password):
        self.send_keys(self._USERNAME_INPUT, username)
        self.send_keys(self._PASSWORD_INPUT, password)
        self.click(self._LOGIN_BTN)

    def get_error_message(self):
        return self.get_text(self._ERROR_MSG)

    def is_dashboard_displayed(self):
        # Kiểm tra xem logo trang chủ có hiện không (chứng tỏ login thành công)
        try:
            self.find_element(self._APP_LOGO)
            return True
        except:
            return False
    