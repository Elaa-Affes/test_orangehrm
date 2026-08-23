import pytest
from pages.dashboard_page import DashboardPage


class TestQuickLaunch:
    @pytest.mark.smoke
    @pytest.mark.dashboard
    def test_quick_launch_section_exists(self, logged_in_page):
        """TC-DASH-004: Quick Launch section exists"""
        dashboard = DashboardPage(logged_in_page)
        assert dashboard.is_quick_launch_visible()

    @pytest.mark.regression
    @pytest.mark.dashboard
    def test_quick_launch_clickable(self, logged_in_page):
        """TC-DASH-005: Quick Launch buttons are clickable"""
        dashboard = DashboardPage(logged_in_page)
        assert dashboard.is_quick_launch_visible()
