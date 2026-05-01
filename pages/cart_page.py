from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    # 页面元素
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def get_cart_item_count(self):
        items = self.driver.find_elements(*self.CART_ITEMS)
        return len(items)

    def go_to_checkout(self):
        self.find_element(self.CHECKOUT_BUTTON).click()