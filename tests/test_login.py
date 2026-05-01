import pytest
from pages.login_page import LoginPage
from utils.config import Config

@pytest.mark.parametrize("username,password,expected", [
    (Config.USERNAME, Config.PASSWORD, "Products"),   # 成功登录
    ("invalid_user", "invalid_pass", "Epic sadface")  # 失败登录
])
def test_login(driver, username, password, expected):
    login_page = LoginPage(driver)
    login_page.login(username, password)
    
    if expected == "Products":
        assert "Products" in driver.page_source
    else:
        assert expected in driver.page_source