from .. import by, ui
from selene.conditions import visible, clickable


class HealthTab:
    """健康TAB页面对象"""

    # 登录卡片
    login_card = ui.element({
        'ANDROID': by.xpath('//*[contains(@text, "点击登录") or contains(@content-desc, "登录")]')
    })

    # 健康数据区域（示例）
    step_count = ui.element({
        'ANDROID': by.xpath('//*[contains(@text, "步数")]')
    })

    # 心率数据（示例）
    heart_rate = ui.element({
        'ANDROID': by.xpath('//*[contains(@text, "心率")]')
    })


    def click_login_card(self):
        """点击登录卡片"""
        self.login_card.should_be(visible).should_be(clickable).click()
        return self

    def is_login_card_visible(self):
        """检查登录卡片是否可见"""
        return self.login_card.is_displayed()

    def ensure_on_health_tab(self):
        """确保当前在健康Tab页面"""
        # 可以通过检查某些健康Tab特有的元素来确认
        self.step_count.should_be(visible)
        return self

# 创建页面实例
health_tab = HealthTab()