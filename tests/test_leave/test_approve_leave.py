import pytest
from pages.leave_page import LeavePage


class TestApproveLeave:
    """Test suite for approving leave"""

    @pytest.mark.smoke
    @pytest.mark.leave
    def test_leave_list_page_loads(self, logged_in_page):
        """TC-LEAVE-003: Leave list page loads"""
        leave = LeavePage(logged_in_page)
        leave.navigate_to_leave()

        assert leave.is_leave_page_loaded(), f"Leave list not loaded. URL: {logged_in_page.url}"
