from .. import by, ui

page = ui.element({
    'IOS': by.accessibility_id('uptick.DrawerMenu'),
    'WEB': by.css('[data-testid="menu-toggler-block"]'),
    'ANDROID': by.xpath('//*[@resource-id="com.mi.health:id/targetView" and @content-desc="活力指标"]')
})
