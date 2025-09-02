import pytest
from selene import browser
from selene.browser import set_driver
import config
from testlib.ui import driver, application


@pytest.fixture(scope='session' if config.test_run.ONE_SESSION else 'function')
def app():
    ui_driver = driver.get()  #创建Appium驱动
    #Selene本身是一个Web自动化框架，它默认使用Selenium WebDriver，
    # Selene框架 → 使用 → Appium驱动 → 控制 → 手机设备
    # "Selene啊，请你不要用默认的Selenium驱动了，请使用这个Appium驱动来执行所有操作，但是继续保持你简洁的语法风格！"
    #browser.config.driver = ui_driver  # ui_driver: Appium驱动实例
    set_driver(ui_driver)
    print("当前会话ID:", ui_driver.session_id)  # 添加这行代码打印会话ID
    yield application           # 提供application模块给测试用例

    driver.close(ui_driver)      # 测试结束后清理


@pytest.fixture(autouse=config.test_run.BROWSER_LOGS and config.test_run.IS_WEB)
def browser_log(app):
    """Printing browser logs for web tests"""
    yield

    print("\n\tBROWSER CONSOLE LOGS:")
    for log in app.driver.get_log('browser'):
        print(f'\n{log}\n')
