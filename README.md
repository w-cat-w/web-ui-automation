# Web UI Automation Project

使用 Playwright + Pytest 的 Web UI 自动化测试项目。

## 项目结构

```
web-ui-automation/
├── conftest.py              # pytest 配置文件和 fixtures
├── pytest.ini               # pytest 配置
├── requirements.txt         # Python 依赖
├── .env.example             # 环境变量示例
├── .gitignore              # Git 忽略配置
├── README.md               # 项目说明
├── utils/                  # 工具类
│   ├── __init__.py
│   └── helpers.py          # 辅助函数（截图、日志、等待）
├── page_objects/           # 页面对象
│   ├── __init__.py
│   ├── base_page.py        # 页面基类
│   └── home_page.py        # 首页对象
├── tests/                  # 测试用例
│   ├── __init__.py
│   ├── test_example.py     # 示例测试
│   └── test_home_page.py   # 首页测试
└── reports/                # 测试报告
    └── screenshots/        # 截图
```

## 安装

1. 克隆项目
2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 安装 Playwright 浏览器：
```bash
playwright install
```

4. 配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，修改配置
```

## 运行测试

运行所有测试：
```bash
pytest
```

运行指定测试：
```bash
pytest tests/test_home_page.py
```

生成 HTML 报告：
```bash
pytest --html=reports/report.html
```

生成 Allure 报告：
```bash
pytest --alluredir=allure-results
allure generate allure-results
```

## 测试配置

在 `conftest.py` 和 `.env` 中配置：

- `BASE_URL`: 测试网站基础 URL
- `HEADLESS`: 是否无头模式运行
- `TIMEOUT`: 超时时间（毫秒）

## 最佳实践

1. 每个测试用例独立运行
2. 使用 Page Object 模式组织代码
3. 重要步骤添加截图
4. 使用显式等待，避免 sleep
5. 定期清理测试数据

## 许可证

MIT
