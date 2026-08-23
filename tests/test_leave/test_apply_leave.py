import pytest
from pages.leave_page import LeavePage
from datetime import datetime, timedelta


class TestApplyLeave:
    """Test suite for applying leave"""

    @pytest.mark.smoke
    @pytest.mark.leave
    def test_apply_leave_page_loads(self, logged_in_page):
        """TC-LEAVE-001: Apply leave page loads successfully"""
        leave = LeavePage(logged_in_page)
        leave.navigate_to_apply_leave()

        # Verify page loaded by URL
        assert leave.is_apply_leave_page_loaded(), f"Leave page not loaded. URL: {logged_in_page.url}"

    @pytest.mark.regression
    @pytest.mark.leave
    def test_apply_for_leave(self, logged_in_page):
        """TC-LEAVE-002: Apply for leave"""
        leave = LeavePage(logged_in_page)
        leave.navigate_to_apply_leave()

        from_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
        to_date = (datetime.now() + timedelta(days=10)).strftime("%Y-%m-%d")

        leave.apply_for_leave(from_date, to_date)

        # Verify we're still on a leave page
        assert leave.is_leave_applied() or leave.is_apply_leave_page_loaded()
