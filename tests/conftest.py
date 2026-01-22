import pytest
from selenium import webdriver
from utils.config_reader import load_config
import allure
from datetime import datetime

@pytest.fixture(scope="function")
def config_data():
    return load_config()

@pytest.fixture(scope="function")
def driver(config_data):
    # --- CẤU HÌNH CHROME OPTIONS ĐỂ TẮT POPUP ---
    options = webdriver.ChromeOptions() 
    # Tạo preferences để tắt Password Manager và tính năng tự động điền
    prefs = {
        "credentials_enable_service": False,     # Tắt hỏi lưu mật khẩu
        "profile.password_manager_enabled": False, # Tắt trình quản lý mật khẩu (nguyên nhân gây popup)
        "profile.password_manager_leak_detection": False, # Tắt phát hiện rò rỉ mật khẩu
    }
    options.add_experimental_option("prefs", prefs)
    # Thêm các argument hữu ích khác để test ổn định hơn
    options.add_argument("--disable-notifications") # Tắt thông báo push
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--start-maximized")
    # Khởi tạo driver với options đã cấu hình
    driver = webdriver.Chrome(options=options)
    driver.get(config_data["base_url"])
    yield driver
    driver.quit()

# Giữ nguyên phần hook chụp ảnh màn hình bên dưới (nếu có)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        try:
            driver = item.funcargs['driver']
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"Screenshot_{datetime.now()}",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Fail to take screenshot: {e}")