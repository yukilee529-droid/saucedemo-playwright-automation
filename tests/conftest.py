"""Pytest 公共夹具：Playwright 浏览器生命周期与失败截图。"""
import os
import pytest
from playwright.sync_api import sync_playwright

from config.config import BROWSER, HEADLESS


@pytest.fixture
def page():
    """启动浏览器、新建页面，用例结束后关闭。"""
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, BROWSER)
        browser = browser_type.launch(headless=HEADLESS)
        page = browser.new_page()
        yield page
        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """用例失败时自动截图到 screenshots/。"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            path = os.path.join("screenshots", f"{item.name}.png")
            page.screenshot(path=path)
