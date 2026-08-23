import pytest
from pages.login_page import LoginPage


class TestLoginInvalid:
    """Test suite for invalid login scenarios"""

    @pytest.mark.negative
    @pytest.mark.login
    def test_login_with_invalid_password(self, page):
        """TC-LOGIN-004: Login with invalid password"""
        login = LoginPage(page)
        login.open().login("Admin", "wrongpassword")

        assert "Invalid credentials" in login.get_error_message()

    @pytest.mark.negative
    @pytest.mark.login
    def test_login_with_invalid_username(self, page):
        """TC-LOGIN-005: Login with invalid username"""
        login = LoginPage(page)
        login.open().login("wronguser", "admin123")

        assert "Invalid credentials" in login.get_error_message()

    @pytest.mark.negative
    @pytest.mark.login
    def test_login_with_empty_username(self, page):
        """TC-LOGIN-006: Login with empty username only"""
        login = LoginPage(page)
        login.open().login("", "admin123")

        assert login.is_visible("span.oxd-input-field-error-message")

    @pytest.mark.negative
    @pytest.mark.login
    def test_login_with_empty_password(self, page):
        """TC-LOGIN-007: Login with empty password only"""
        login = LoginPage(page)
        login.open().login("Admin", "")

        assert login.is_visible("span.oxd-input-field-error-message")

    @pytest.mark.edge
    @pytest.mark.login
    def test_login_with_special_characters(self, page):
        """TC-LOGIN-008: Login with special characters in username"""
        login = LoginPage(page)
        login.open().login("<script>alert(1)</script>", "admin123")

        assert "Invalid credentials" in login.get_error_message()
