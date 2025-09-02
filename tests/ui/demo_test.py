from selene.conditions import visible

import config


def test_complete_login_flow(app):
    """完整的登录流程测试"""
    # 进入健康Tab页面
    app.visit_page(page_name='health')
    # 使用完整的登录流程
    app.login_with(
        email=config.auth.DEFAULT_LOGIN,
        password=config.auth.DEFAULT_PASSWORD
    )
    # 验证登录成功
    app.navigation_button.page.should_be(visible)

# 第一个测试用例：使用用户名和密码登录
def test_login_by_default_user(app):  # 给用例加上usefixtures标记
    # 访问登录页面
    app.visit_page(page_name='health')
    # 在登录表单中输入凭据并提交
    # 使用预定义的默认用户登录
    app.login_as(as_user='default')
    # 验证登录成功后导航按钮可见（断言登录成功）
    app.navigation_button.page.should_be(visible)

# 第二个测试用例：使用默认用户登录
def test_direct_login(app):
    """直接登录测试（保持向后兼容）"""
    # 这个方法适用于已经处于登录页面的情况
    app.simple_login_with(
        email=config.auth.DEFAULT_LOGIN,
        password=config.auth.DEFAULT_PASSWORD
    )
    # 验证登录成功
    app.navigation_button.page.should_be(visible)
