```markdown
# Selenium + Pytest Framework (Exam Ready)

## 📖 Giới thiệu
Framework tự động hóa kiểm thử web sử dụng **Selenium** và **Pytest**.
Tính năng nổi bật:
- **Page Object Model (POM):** Tách biệt giao diện và logic test.
- **Smart Waits:** Loại bỏ `sleep`, sử dụng `WebDriverWait` thông minh.
- **Data Driven:** Chạy test với dữ liệu từ file CSV.
- **Reporting:** Tự động xuất báo cáo HTML kèm **Ảnh chụp màn hình (Screenshot)** khi fail.

## ⚙️ Yêu cầu cài đặt
1. Tạo môi trường ảo:
   ```bash
   python -m venv .venv

```

2. Kích hoạt môi trường:
* Windows: `.venv\Scripts\Activate`
* Mac/Linux: `source .venv/bin/activate`


3. Cài đặt thư viện:
```bash
pip install selenium pytest pytest-html

```



## 📂 Cấu trúc dự án

```text
python_with_selenium/
│
├── pages/                  # Page Objects (Chứa Locator & Action)
│   ├── base_page.py        # [CORE] Chứa các hàm find, click, send_keys, is_visible
│   ├── login_page.py       # Ví dụ trang Login
│   └── exam_page.py        # (Dùng cho bài thi)
│
├── tests/                  # Test Cases
│   ├── conftest.py         # [SETUP] Quản lý Driver & Chụp ảnh khi lỗi
│   ├── test_login.py       # Ví dụ test Login
│   └── test_exam.py        # (File test chính cho bài thi)
│
├── test_data/              # Dữ liệu test
│   └── login_data.csv      # File CSV
│
├── utils/                  # Công cụ hỗ trợ
│   └── data_from_csv.py    # Hàm đọc file CSV
│
├── screenshots/            # Ảnh chụp lỗi (Tự động tạo)
├── reports/                # Báo cáo HTML (Tự động tạo)
└── pytest.ini              # Cấu hình mặc định

```

## 🧪 Cách chạy test

Vì đã cấu hình trong `pytest.ini`, bạn chỉ cần gõ lệnh ngắn gọn:

**1. Chạy toàn bộ test:**

```bash
pytest

```

**2. Chạy một file cụ thể (Ví dụ file thi):**

```bash
pytest tests/test_exam.py

```

*Kết quả báo cáo sẽ nằm tại: `reports/report.html*`

---

## ⚡ Template cho bài thi (Copy & Paste)

### 1. `pages/exam_page.py`

```python
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ExamPage(BasePage):
    # --- LOCATORS (F12 lấy ID/Xpath điền vào đây) ---
    # INPUT_FIELD = (By.ID, "user-name")
    # SUBMIT_BTN  = (By.XPATH, "//button")

    # --- ACTIONS ---
    # def login(self, user):
    #     self.do_send_keys(self.INPUT_FIELD, user)
    #     self.do_click(self.SUBMIT_BTN)
    pass

```

### 2. `tests/test_exam.py`

```python
import pytest
from pages.exam_page import ExamPage

# ĐIỀN URL ĐỀ BÀI VÀO ĐÂY
URL_DE_THI = "[https://example.com](https://example.com)"

class TestExam:
    
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        driver.get(URL_DE_THI)
        self.page = ExamPage(driver)

    def test_flow_chinh(self, driver):
        # 1. Gọi hàm từ trang ExamPage
        # self.page.login("admin")
        
        # 2. Assert kết quả
        # assert "Dashboard" in driver.title
        pass

```

```

---

