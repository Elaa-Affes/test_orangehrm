import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


class TestLoginValid:
    """Test suite for valid login scenarios"""

    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_with_valid_credentials(self, page):
        """TC-LOGIN-001: Login with valid admin credentials"""
        login = LoginPage(page)
        login.open().login_as_admin()

        dashboard = DashboardPage(page)
        assert dashboard.is_dashboard_displayed(), "Dashboard not displayed after login"

    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_page_title(self, page):
        """TC-LOGIN-002: Verify login page title"""
        login = LoginPage(page)
        login.open()

        assert "OrangeHRM" in login.get_title(), "Login page title incorrect"

    @pytest.mark.regression
    @pytest.mark.login
    def test_login_session_persistence(self, page):
        """TC-LOGIN-003: Session persistence after login"""
        login = LoginPage(page)
        login.open().login_as_admin()

        # Navigate to dashboard directly instead of reload
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
        page.wait_for_timeout(2000)

        dashboard = DashboardPage(page)
        assert dashboard.is_dashboard_displayed(), "Session not preserved"
