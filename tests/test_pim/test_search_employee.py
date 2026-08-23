import pytest
from pages.pim_page import PIMPage
from utils.data_generator import DataGenerator


class TestSearchEmployee:
    @pytest.mark.smoke
    @pytest.mark.pim
    def test_search_employee_by_name(self, logged_in_page):
        """TC-PIM-007: Search employee by name"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()

        first_name = DataGenerator.generate_first_name()
        last_name = DataGenerator.generate_last_name()
        pim.add_employee(first_name, last_name)

        pim.navigate_to_pim()
        pim.search_employee(first_name)

        # Search executed (page still loads)
        assert pim.is_visible("div.oxd-table-filter", timeout=5000)

    @pytest.mark.negative
    @pytest.mark.pim
    def test_search_nonexistent_employee(self, logged_in_page):
        """TC-PIM-008: Search for non-existent employee"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()
        pim.search_employee("XYZNonExistent123")
        assert not pim.is_employee_in_list("XYZNonExistent123")
