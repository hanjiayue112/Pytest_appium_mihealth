#### **1. 项目概述**

这是一个基于 Pytest + Appium + Selene 的自动化测试项目，专门用于测试小米健康（MI Health）应用的UI功能。项目支持多平台测试（Android、iOS、Web），采用模块化设计，具有良好的可扩展性和维护性。



#### **2. 项目结构**

Pytest\_appium\_mihealth/

├── config/                    # 配置文件目录

│   ├── \_\_init\_\_.py           # 配置包初始化文件

│   ├── auth.py               # 认证配置管理

│   ├── env.py                # 环境变量管理

│   ├── routing.py            # 路由URL配置

│   └── test\_run.py           # 测试运行配置

├── scripts/                  # 脚本目录

│   ├── install\_deps.sh       # 安装依赖脚本

│   ├── run\_android\_tests.sh  # Android测试运行脚本

│   ├── run\_ios\_tests.sh      # iOS测试运行脚本

│   └── run\_web\_tests.sh      # Web测试运行脚本

├── testlib/                  # 测试库目录

│   └── ui/                   # UI测试相关库

│       ├── pages/            # 页面对象模型

│       │   ├── health\_tab.py     # 健康Tab页面

│       │   ├── login\_form.py     # 登录表单页面

│       │   ├── navigation\_button.py # 导航按钮

│       │   └── team\_form.py       # 团队表单页面

│       ├── application.py    # 应用层封装

│       ├── by.py             # 元素定位工具

│       ├── driver.py         # 驱动管理

│       └── ui.py             # UI工具

├── tests/                    # 测试用例目录

│   ├── ui/                  # UI测试用例

│   │   └── demo\_test.py     # 示例测试用例

│   └── conftest.py          # Pytest配置和fixture

├── .gitignore               # Git忽略规则

├── Pipfile                  # Python依赖管理

├── Pipfile.lock            # 依赖锁文件

├── README.md               # 项目说明文档

├── \_\_init\_\_.py             # 项目初始化文件

└── tox.ini                 # Tox测试配置

#### **3. 依赖包**

项目主要依赖以下Python包：



pytest: 测试框架



selene: UI自动化测试库



appium-python-client: Appium Python客户端



selenium: Web自动化测试



webdriver-manager: 浏览器驱动管理



使用Pipenv管理依赖，安装命令：

pipenv install



或使用scripts目录下的安装脚本：

./scripts/install\_deps.sh



#### **4. 项目逻辑**

##### 配置管理 (config/)

env.py: 环境变量管理，支持从系统环境变量读取配置



auth.py: 用户认证信息管理，支持多用户配置



routing.py: 应用路由URL配置



test\_run.py: 测试运行配置，包括平台选择、超时设置、Appium服务器配置等



##### 驱动管理 (testlib/ui/driver.py)

根据配置的平台类型(ANDROID/IOS/WEB)创建对应的驱动实例



封装了Appium和Selenium驱动的创建逻辑



提供统一的驱动关闭方法



##### 页面对象模型 (testlib/ui/pages/)

health\_tab.py: 健康Tab页面的元素定位和操作



login\_form.py: 登录表单的元素定位和登录流程



navigation\_button.py: 导航按钮元素定位



team\_form.py: 团队表单元素定位和操作



##### 应用层封装 (testlib/ui/application.py)

提供高级别的应用操作接口



封装完整的业务流程（如登录流程）



提供页面导航功能



##### 测试用例 (tests/ui/)

demo\_test.py: 示例测试用例，展示如何使用框架进行测试



支持完整的登录流程测试



提供多种登录方式的测试示例



##### 测试配置 (tests/conftest.py)

定义Pytest fixture，管理测试生命周期



根据配置创建和销毁驱动实例



支持会话级和函数级的测试隔离

