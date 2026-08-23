import pytest
from pages.leave_page import LeavePage


class TestRejectLeave:
    """Test suite for rejecting leave"""

    @pytest.mark.smoke
    @pytest.mark.leave
    def test_leave_page_accessible(self, logged_in_page):
        """TC-LEAVE-004: Leave page is accessible"""
        leave = LeavePage(logged_in_page)
        leave.navigate_to_leave()

        assert leave.is_leave_page_loaded()
