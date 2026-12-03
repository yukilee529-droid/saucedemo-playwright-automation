# SauceDemo Playwright Automation Framework

基于 **Python + Playwright + Pytest** 的 Web UI 自动化测试框架，采用 **Page Object Model（POM）** 分层设计，对公开练习站点 [SauceDemo](https://www.saucedemo.com) 的登录、商品、购物车与结账流程进行端到端自动化验证。

> 姊妹项目（Selenium 实现）：`saucedemo-ui-automation`，两者被测站点与用例一致，便于对比 Selenium 与 Playwright 的差异。

## 技术栈

- **语言**：Python 3
- **UI 自动化**：Playwright（同步 API）
- **测试框架**：Pytest
- **报告**：pytest-html
- **版本管理**：Git

## 项目结构

```
saucedemo-playwright-automation/
├── config/          # 全局配置（URL、浏览器引擎、超时、账号），支持环境变量覆盖
├── pages/           # 页面对象层（POM）
│   ├── base_page.py    # 基础页面：封装通用操作
│   └── login_page.py   # 登录页：定位器与业务操作
├── tests/           # 测试用例层
│   ├── conftest.py     # 浏览器 fixture、失败自动截图
│   └── test_login.py   # 登录相关用例
├── utils/           # 工具函数（持续扩展）
├── reports/         # HTML 测试报告（运行后生成）
└── screenshots/     # 失败截图（自动生成）
```

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 安装 Playwright 浏览器（首次）
playwright install chromium

# 3. 运行全部用例
pytest

# 4. 只跑冒烟用例
pytest -m smoke

# 5. 切换浏览器引擎（chromium / firefox / webkit）
BROWSER=firefox pytest
```

## 设计亮点

- **自动等待（Auto-waiting）**：Playwright 操作前自动检查元素是否可见、稳定、可点击、可接收事件，无需手动写显式等待，从根源减少 flaky 用例。
- **POM 分层**：定位器与测试逻辑解耦，页面变更只需修改对应 Page 类。
- **失败自动截图**：通过 pytest hook 在用例失败时自动保存截图。
- **多浏览器引擎**：一套 API 可驱动 Chromium、Firefox、WebKit。
- **配置化**：URL、引擎、超时、账号集中管理，支持环境变量切换。

## 测试场景

- 标准用户登录成功并跳转商品页
- 锁定用户登录被拒并提示错误
- 空账号密码提交的前端校验

## 后续规划（Roadmap）

- [ ] 商品列表、购物车、结账流程的 Page 类与端到端用例
- [ ] Playwright 断言（expect）与网络拦截（route / mock）
- [ ] 数据驱动与并行执行
- [ ] 接入 GitHub Actions 实现 CI 自动执行
