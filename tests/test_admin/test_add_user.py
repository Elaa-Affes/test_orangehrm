import pytest
from pages.admin_page import AdminPage
from pages.pim_page import PIMPage
from utils.data_generator import DataGenerator


class TestAddUser:
    @pytest.mark.smoke
    @pytest.mark.admin
    def test_admin_page_loads(self, logged_in_page):
        """TC-ADMIN-001: Admin page loads"""
        admin = AdminPage(logged_in_page)
        admin.navigate_to_admin()
        assert admin.is_visible(admin.ADD_BUTTON, timeout=15000)

    @pytest.mark.regression
    @pytest.mark.admin
    def test_add_user_form_opens(self, logged_in_page):
        """TC-ADMIN-002: Add user form opens"""
        admin = AdminPage(logged_in_page)
        admin.navigate_to_admin()
        admin.click(admin.ADD_BUTTON)
        assert admin.is_visible(admin.SAVE_BUTTON, timeout=10000)
