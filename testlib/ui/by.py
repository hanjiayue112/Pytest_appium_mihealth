# 元素定位工具

# 导入Appium特有的移动端定位方式
from appium.webdriver.common.mobileby import MobileBy
# 导入Selene框架的定位支持模块
from selene.support import by


def accessibility_id(_id):
    return MobileBy.ACCESSIBILITY_ID, _id


css = by.css  # CSS选择器定位，如 css('#login-btn')
xpath = by.xpath   # xpath = by.xpath：XPath定位，如 xpath('//Button')
