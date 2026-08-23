import pytest
from pages.pim_page import PIMPage
from utils.data_generator import DataGenerator


class TestAddEmployee:
    @pytest.mark.smoke
    @pytest.mark.pim
    def test_add_employee_with_valid_data(self, logged_in_page):
        """TC-PIM-001: Add employee with valid data"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()

        first_name = DataGenerator.generate_first_name()
        last_name = DataGenerator.generate_last_name()
        emp_id = pim.add_employee(first_name, last_name)

        assert emp_id is not None

    @pytest.mark.regression
    @pytest.mark.pim
    def test_add_employee_with_middle_name(self, logged_in_page):
        """TC-PIM-002: Add employee with middle name"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()

        first_name = DataGenerator.generate_first_name()
        middle_name = DataGenerator.generate_first_name()
        last_name = DataGenerator.generate_last_name()
        emp_id = pim.add_employee(first_name, last_name, middle_name)

        assert emp_id is not None

    @pytest.mark.negative
    @pytest.mark.pim
    def test_add_employee_without_required_fields(self, logged_in_page):
        """TC-PIM-003: Validation - missing required fields"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()
        pim.click(pim.ADD_BUTTON)
        pim.click(pim.SAVE_BUTTON)

        # Should still be on add page (form not submitted)
        assert pim.is_visible("input[name='firstName']", timeout=5000)

    @pytest.mark.edge
    @pytest.mark.pim
    def test_add_employee_with_long_name(self, logged_in_page):
        """TC-PIM-004: Add employee with very long name"""
        pim = PIMPage(logged_in_page)
        pim.navigate_to_pim()
        emp_id = pim.add_employee("A" * 50, "Test")

        assert emp_id is not None
