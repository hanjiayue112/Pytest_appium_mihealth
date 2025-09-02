# UI工具

# 导入Selene的元素查找函数
# s：查找单个元素
# ss：查找多个元素
from selene.support.jquery_style_selectors import s, ss
# from selene.conditions import enabled

# 导入项目配置，用于判断当前运行平台
import config

# 根据当前平台选择对应的定位器
def locator_for_platform(selectors):
    # 返回当前平台对应的定位器，如果不存在返回'Undefined Selector'
    return selectors.get(config.test_run.PLATFORM, 'Undefined Selector')

# 创建平台特定的单个元素查找器
def element(selectors):
    # s((By.XPATH, '(//android.widget.EditText)[1]'))，返回: <selene.element.Element 对象>
    return s(locator_for_platform(selectors))

# 创建平台特定的多个元素查找器：返回所有匹配的元素，而不是第一个
def elements(selectors):
    return ss(locator_for_platform(selectors))


# def hacked_click(by_element):
#     # 11.3 mac os problems with enabled, but not visible elements
#     by_element.should_be(enabled)
#     selenium_element = by_element.__delegate__
#     selenium_element.click()
#     return by_element
