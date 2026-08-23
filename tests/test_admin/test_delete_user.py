import pytest
from pages.admin_page import AdminPage


class TestDeleteUser:
    @pytest.mark.smoke
    @pytest.mark.admin
    def test_admin_page_accessible(self, logged_in_page):
        """TC-ADMIN-004: Admin page accessible"""
        admin = AdminPage(logged_in_page)
        admin.navigate_to_admin()
        assert "admin" in logged_in_page.url
