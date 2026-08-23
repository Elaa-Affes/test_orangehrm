import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


class TestLoginLogout:
    """Test suite for logout functionality"""

    @pytest.mark.smoke
    @pytest.mark.login
    def test_logout_functionality(self, logged_in_page):
        """TC-LOGIN-009: Logout and verify redirect to login"""
        login = LoginPage(logged_in_page)
        login.logout()

        assert login.is_on_login_page(), "Not redirected to login page after logout"

    @pytest.mark.regression
    @pytest.mark.login
    def test_logout_and_relogin(self, logged_in_page):
        """TC-LOGIN-010: Logout and login again"""
        login = LoginPage(logged_in_page)
        login.logout()

        assert login.is_on_login_page()

        login.login_as_admin()
        assert DashboardPage(logged_in_page).is_dashboard_displayed()

    @pytest.mark.regression
    @pytest.mark.login
    def test_forgot_password_link_visible(self, page):
        """TC-LOGIN-011: Forgot password link is visible"""
        login = LoginPage(page)
        login.open()

        assert login.is_visible("p.oxd-text:has-text('Forgot your password?')")

    @pytest.mark.edge
    @pytest.mark.login
    def test_forgot_password_flow(self, page):
        """TC-LOGIN-012: Forgot password reset flow"""
        login = LoginPage(page)
        login.open()
        login.click_forgot_password()
        login.reset_password("Admin")

        # After reset, URL should contain requestPasswordResetCode
        assert "requestPasswordResetCode" in page.url or \
               "resetPassword" in page.url or \
               login.is_visible("h6.oxd-text--h6", timeout=10000)
