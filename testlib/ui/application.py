import config
from selene import browser
from .pages import login_form
from .pages import team_form
from .pages import navigation_button
from .pages.health_tab import health_tab
import time

login_form = login_form
team_form = team_form
navigation_button = navigation_button
health_tab = health_tab

def ensure_on_health_tab():
    """确保当前在健康Tab页面"""
    try:
        health_tab.ensure_on_health_tab()
        return True
    except:
        # 如果不在健康Tab，可能需要导航到健康Tab
        # 这里可以根据实际应用添加导航逻辑
        print("可能需要手动导航到健康Tab")
        return False

def login_with(email, password):
    """完整的登录流程"""
    # 1. 确保在健康Tab页面
    ensure_on_health_tab()

    # 2. 点击登录卡片
    health_tab.click_login_card()

    # 等待页面跳转
    time.sleep(2)

    # 3. 使用完整的登录流程（包括选择登录方式和同意协议）
    login_form.complete_login_with(email, password)

# 使用预设用户快速登录
def login_as(as_user):
    # 从配置中获取用户信息
    user = config.auth.get_user(as_user)
    # 调用登录表单的登录方法
    login_with(email=user['email'], password=user['password'])

def simple_login_with(email, password):
    """简单的直接登录（保持向后兼容）"""
    login_form.login_with(email, password)

# 验证页面名称是否有效
def assert_page_name(page_name):
    pages = ['login', 'health', 'login_selection']
    if page_name not in pages:
        raise ValueError(f'Undefined {page_name} page name. Should be in {pages} pages')

# 导航到指定页面
def visit_page(page_name):
    page = page_name.lower()
    assert_page_name(page)
    # 如果是Web测试，打开登录页面URL
    # 如果是移动端测试：什么都不做（因为移动端应用会自动启动到初始页面）
    if config.test_run.IS_WEB:
        browser.open_url(config.routing.LOGIN_PAGE_URL)
    elif page_name.lower() == 'health':
        ensure_on_health_tab()
    # uncomment if your mobile app have environment choosing screen
    # if page_name.lower() == 'login':
    #     if config.test_run.IS_MOBILE:
    #         team_form.type_url(text=config.routing.ORGANIZATION_URL)
