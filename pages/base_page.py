from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config_reader import load_config

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        
        # Đọc cấu hình timeout từ file json
        try:
            config = load_config()
            self.timeout = int(config.get("timeout", 10))
        except Exception as e:
            print(f"Warning: Could not load timeout from config. Using default 10s. Error: {e}")
            self.timeout = 10
            
        self.wait = WebDriverWait(driver, self.timeout)

    def wait_for_element(self, locator):
        """Chờ và trả về element khi nó hiển thị (Đúng yêu cầu đề bài)"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_element(self, locator):
        """Hàm wrapper trỏ về wait_for_element"""
        return self.wait_for_element(locator)

    def click(self, locator):
        """Chờ click được rồi mới click"""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def send_keys(self, locator, text):
        """Xóa text cũ và nhập text mới"""
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Lấy text của element"""
        return self.wait_for_element(locator).text