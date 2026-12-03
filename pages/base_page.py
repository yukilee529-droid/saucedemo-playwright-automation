"""基础页面：封装通用操作。
Playwright 定位器自带自动等待（auto-waiting），无需手动写显式等待。"""
from config.config import DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, page):
        self.page = page
        # 统一设置默认超时，所有操作自动等待元素可操作
        self.page.set_default_timeout(DEFAULT_TIMEOUT)

    def open(self, url):
        """打开指定网址。"""
        self.page.goto(url)

    def click(self, selector):
        """点击元素（自动等待可点击）。"""
        self.page.locator(selector).click()

    def fill(self, selector, text):
        """输入文本（自动清空再填）。"""
        self.page.locator(selector).fill(text)

    def get_text(self, selector):
        """读取元素文本。"""
        return self.page.locator(selector).inner_text()

    def is_visible(self, selector):
        """元素是否可见。"""
        return self.page.locator(selector).is_visible()

    @property
    def title(self):
        return self.page.title()
