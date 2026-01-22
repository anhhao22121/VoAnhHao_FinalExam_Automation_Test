from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Locator
    _ADD_TO_CART_BUTTONS = (By.CLASS_NAME, "btn_inventory") 
    _CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    
    def add_products_to_cart(self, quantity=3):
        buttons = self.wait.until(lambda d: d.find_elements(*self._ADD_TO_CART_BUTTONS))
        for i in range(quantity):
            buttons[i].click()
            
    def go_to_cart(self):
        self.click(self._CART_ICON)