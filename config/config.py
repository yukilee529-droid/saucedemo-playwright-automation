"""全局配置：URL、浏览器、超时与测试账号。
支持环境变量覆盖，避免硬编码。"""
import os

# 被测站点
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

# Playwright 浏览器引擎：chromium / firefox / webkit
BROWSER = os.getenv("BROWSER", "chromium")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

# 超时（毫秒，Playwright 单位为 ms）
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10000"))

# SauceDemo 内置测试账号
USERS = {
    "standard": ("standard_user", "secret_sauce"),
    "locked": ("locked_out_user", "secret_sauce"),
    "problem": ("problem_user", "secret_sauce"),
    "performance": ("performance_glitch_user", "secret_sauce"),
}
