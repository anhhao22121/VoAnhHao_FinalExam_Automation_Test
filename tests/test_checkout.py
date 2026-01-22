import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from time import sleep

@allure.epic("Final Exam")
@allure.feature("Checkout Feature")
class TestCheckout:

    @allure.story("Scenario 2: Add 3 Products and Complete Checkout")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_checkout_flow(self, driver, config_data):
        # --- BƯỚC 1: Login (Điều kiện tiên quyết) ---
        login_page = LoginPage(driver)
        user = config_data["valid_user"]
        # Thực hiện login
        login_page.login(user["username"], user["password"])
        # Verify nhẹ để chắc chắn đã vào được bên trong (Sau khi đã đóng modal)
        assert "inventory.html" in driver.current_url
        
        # --- BƯỚC 2: Thêm 3 sản phẩm vào giỏ ---
        inventory_page = InventoryPage(driver)
        inventory_page.add_products_to_cart(3) 
        inventory_page.go_to_cart()
        # --- BƯỚC 3: Bắt đầu Checkout ---
        checkout_page = CheckoutPage(driver)
        checkout_page.click_checkout()
        # --- BƯỚC 4: Điền thông tin giao hàng ---
        info = config_data["checkout_info"]
        checkout_page.enter_checkout_info(
            firstname=info["firstname"], 
            lastname=info["lastname"], 
            zipcode=info["zip"]
        )
        checkout_page.click_continue()
        
        # --- BƯỚC 5: Hoàn tất (Finish) ---
        checkout_page.click_finish()
        
        # --- BƯỚC 6: Verify thông báo thành công ---
        actual_header, actual_text = checkout_page.get_success_message()
        sleep(5)
        assert "Thank you for your order!" in actual_header
        assert "Your order has been dispatched" in actual_text
        assert "pony can get there!" in actual_text