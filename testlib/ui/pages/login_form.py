from .. import by, ui
from selene.conditions import visible, clickable

# 定义页面元素（使用平台特定的定位器）
user_email = ui.element({
    'IOS': by.accessibility_id('emailInput'),
    'WEB': by.css('[type=login]'),
    'ANDROID': by.xpath('(//android.widget.EditText)[1]') # 查找页面中第一个EditText（文本输入框）元素
})
# user_email = <selene.element.Element 对象>，对象包含了所有查找和操作email输入框所需的信息和能力

user_password = ui.element({
    'IOS': by.accessibility_id('passwordInput'),
    'WEB': by.css('[type=password]'),
    'ANDROID': by.xpath('(//android.widget.EditText)[2]') # 查找页面中第二个EditText（文本输入框）元素
})

submit_button = ui.element({
    'IOS': by.accessibility_id('signin-button'),
    'WEB': by.css('[type="submit"]'),
    'ANDROID': by.xpath('//*[@resource-id="com.xiaomi.account:id/btn_login"]')
})  # 在FrameLayout下的第二个ViewGroup中查找TextView元素

# 账号密码登录
account_password_option = ui.element({
    'ANDROID': by.xpath('//*[contains(@text, "账号密码登录")]')
})

# 协议同意复选框 - 使用更准确的定位
agreement_checkbox = ui.element({
    'ANDROID': by.xpath('//*[contains(@text, "已阅读并同意")]/preceding-sibling::*[@clickable="true"]')
})

# 备选定位方式
agreement_checkbox_alt = ui.element({
    'ANDROID': by.xpath('//android.widget.CheckBox[following-sibling::*[contains(@text, "用户协议")]]')
})

def login_with(email, password):
    user_email.set(email)
    user_password.set(password)
    submit_button.click()

def select_account_password_login():
    """选择账号密码登录方式"""
    account_password_option.should_be(visible).click()

def agree_to_terms():
    """同意用户协议 - 点击圆圈按钮"""
    try:
        # 先尝试第一种定位方式
        agreement_checkbox.should_be(visible).click()
    except:
        try:
            # 如果第一种失败，尝试第二种定位方式
            agreement_checkbox_alt.should_be(visible).click()
        except:
            # 如果都失败，可能需要手动处理
            print("无法找到协议复选框，可能需要检查元素定位")
            raise


def complete_login_with(email, password):
    """完整的登录流程（包括选择登录方式和同意协议）"""
    # 选择账号密码登录
    select_account_password_login()

    # 等待页面加载
    import time
    time.sleep(1)

    # 同意协议
    agree_to_terms()

    # 输入凭据并登录
    user_email.set(email)
    user_password.set(password)
    submit_button.click()