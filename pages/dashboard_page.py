from pages.base_page import BasePage


class DashboardPage(BasePage):
    DASHBOARD_HEADER = "h6.oxd-text--h6"
    # Generic selectors that work on OrangeHRM
    WIDGET_CONTAINER = "div.orangehrm-dashboard-widget"
    QUICK_LAUNCH_CONTAINER = "div.orangehrm-quick-launch"

    def is_dashboard_displayed(self) -> bool:
        return self.is_visible(self.DASHBOARD_HEADER, timeout=15000)

    def is_quick_launch_visible(self) -> bool:
        return self.is_visible(self.QUICK_LAUNCH_CONTAINER, timeout=5000)

    def has_any_widget(self) -> bool:
        return self.is_visible(self.WIDGET_CONTAINER, timeout=5000)

    def click_quick_launch_item(self, text: str):
        selector = f"div.orangehrm-quick-launch button:has-text('{text}')"
        self.click(selector)
        self.page.wait_for_timeout(3000)
        return self

    def get_dashboard_title(self) -> str:
        return self.get_text(self.DASHBOARD_HEADER)
