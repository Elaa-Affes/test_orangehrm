import pytest
from pages.pim_page import PIMPage
from utils.data_generator import DataGenerator


class TestDeleteEmployee:
    @pytest.mark.smoke
    @pytest.mark.pim
    def test_delete_employee(self, logged_in_page):
        """TC-PIM-006: Delete existing employee"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()

        first_name = DataGenerator.generate_first_name()
        last_name = DataGenerator.generate_last_name()
        pim.add_employee(first_name, last_name)

        pim.navigate_to_pim()
        pim.search_employee(f"{first_name} {last_name}")
        pim.delete_employee()

        # After delete, should be back on list
        assert pim.is_visible("div.oxd-table-filter", timeout=5000)
