# SauceDemo Web自动化测试项目

一个基于 **Selenium + pytest + Page Object Model (POM)** 的完整 Web 自动化测试框架示例项目。

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.25-green)
![pytest](https://img.shields.io/badge/pytest-8.3-red)
![WSL2](https://img.shields.io/badge/Environment-WSL2-orange)

## 📋 项目介绍

本项目使用行业标准的自动化测试框架，对 [SauceDemo](https://www.saucedemo.com/) 公开测试网站进行自动化测试，覆盖**登录、商品添加购物车、结账**等核心业务流程。

该项目可直接作为**软件测试工程师简历中的自动化测试实践项目**使用。

## ✨ 技术栈

- **测试框架**：pytest + pytest-html + Allure
- **自动化工具**：Selenium 4
- **设计模式**：Page Object Model (POM)
- **数据驱动**：@pytest.mark.parametrize + fixture
- **环境**：WSL2 + Python 3.10

## 📁 项目结构
SauceDemo-AutoTest/
├── pages/              # 页面对象层 (POM)
├── tests/              # 测试用例层
├── utils/              # 配置文件
├── reports/            # 测试报告
├── conftest.py         # pytest fixtures
├── requirements.txt
└── README.md


## 🚀 快速启动

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行所有测试
pytest -v --html=reports/report.html --self-contained-html

# 3. 生成 Allure 美观报告
pytest --alluredir=reports/allure-results
allure serve reports/allure-results