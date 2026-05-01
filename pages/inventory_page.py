from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # 页面元素
    PAGE_TITLE = (By.CLASS_NAME, "title")
    ADD_TO_CART_BUTTONS = (By.CLASS_NAME, "btn_inventory")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def get_page_title(self):
        return self.find_element(self.PAGE_TITLE).text

    def add_first_item_to_cart(self):
        self.find_element(self.ADD_TO_CART_BUTTONS).click()

    def add_all_items_to_cart(self):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        for button in buttons:
            button.click()

    def go_to_cart(self):
        self.find_element(self.CART_ICON).click()