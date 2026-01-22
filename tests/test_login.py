import pytest
import allure
from pages.login_page import LoginPage
from time import sleep
@allure.epic("Final Exam")
@allure.feature("Login Feature")
class TestLogin:

    @allure.story("Scenario 1: Successful Login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self, driver, config_data):
        # 1. Khởi tạo Page
        login_page = LoginPage(driver)
        
        # 2. Lấy data từ file json và thực hiện Login
        user = config_data["valid_user"]
        login_page.login(user["username"], user["password"])
        
        # 3. Verify kết quả (Theo yêu cầu: check URL hoặc Title)
        assert "inventory.html" in driver.current_url, "Lỗi: Không chuyển hướng đến trang Inventory!"
        sleep(5)
