import pytest
from pages.dashboard_page import DashboardPage


class TestWidgetsDisplay:
    @pytest.mark.smoke
    @pytest.mark.dashboard
    def test_dashboard_header_displayed(self, logged_in_page):
        """TC-DASH-001: Dashboard header is displayed"""
        dashboard = DashboardPage(logged_in_page)
        assert dashboard.is_dashboard_displayed()

    @pytest.mark.smoke
    @pytest.mark.dashboard
    def test_dashboard_has_widgets(self, logged_in_page):
        """TC-DASH-002: Dashboard has widgets"""
        dashboard = DashboardPage(logged_in_page)
        assert dashboard.has_any_widget()

    @pytest.mark.regression
    @pytest.mark.dashboard
    def test_quick_launch_section_exists(self, logged_in_page):
        """TC-DASH-003: Quick Launch section exists"""
        dashboard = DashboardPage(logged_in_page)
        assert dashboard.is_quick_launch_visible()
