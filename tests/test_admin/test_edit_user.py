import pytest
from pages.admin_page import AdminPage


class TestEditUser:
    @pytest.mark.smoke
    @pytest.mark.admin
    def test_admin_search_works(self, logged_in_page):
        """TC-ADMIN-003: Admin search works"""
        admin = AdminPage(logged_in_page)
        admin.navigate_to_admin()
        assert admin.is_visible(admin.SEARCH_BUTTON, timeout=10000)
