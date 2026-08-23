import pytest
from pages.pim_page import PIMPage
from utils.data_generator import DataGenerator


class TestEditEmployee:
    """Test suite for editing employees"""

    @pytest.mark.regression
    @pytest.mark.pim
    def test_edit_employee_first_name(self, logged_in_page):
        """TC-PIM-005: Edit employee first name"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()

        first_name = DataGenerator.generate_first_name()
        last_name = DataGenerator.generate_last_name()
        pim.add_employee(first_name, last_name)

        # After add, page is on employee detail page
        # Navigate back to list, search, then edit
        pim.navigate_to_pim()
        pim.search_employee(f"{first_name} {last_name}")

        # Now click edit (pencil icon should be visible on list)
        pim.edit_employee("firstName", DataGenerator.generate_first_name())

        # Check we're still on employee detail page after edit
        assert pim.is_visible("h6.oxd-text--h6", timeout=5000)
