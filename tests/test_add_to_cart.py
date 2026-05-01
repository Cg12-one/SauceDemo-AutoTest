import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage      # ← 加上这一行导入！
from utils.config import Config

def test_add_to_cart(driver):
    # 先登录
    login_page = LoginPage(driver)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    
    # 添加商品到购物车
    inventory_page = InventoryPage(driver)
    assert inventory_page.get_page_title() == "Products"
    
    inventory_page.add_all_items_to_cart()
    inventory_page.go_to_cart()
    
    # 验证购物车
    cart_page = CartPage(driver)
    assert cart_page.get_cart_item_count() >= 1, "购物车应该至少有1个商品"