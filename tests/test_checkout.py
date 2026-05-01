import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.config import Config

def test_checkout_flow(driver):
    # 登录
    login_page = LoginPage(driver)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    
    # 添加商品
    inventory_page = InventoryPage(driver)
    inventory_page.add_first_item_to_cart()
    inventory_page.go_to_cart()
    
    # 进入结账
    cart_page = CartPage(driver)
    cart_page.go_to_checkout()
    
    # 简单验证进入结账页面
    assert "Checkout" in driver.page_source