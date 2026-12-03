"""登录页面对象：集中管理登录页定位器与操作。"""
from pages.base_page import BasePage
from config.config import BASE_URL


class LoginPage(BasePage):
    # 定位器（CSS 选择器，集中管理）
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "h3[data-test='error']"

    def load(self):
        """打开登录页。"""
        self.open(BASE_URL)

    def login(self, username, password):
        """输入账号密码并点击登录。"""
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_text(self):
        """读取登录失败的错误提示。"""
        return self.get_text(self.ERROR_MESSAGE)
