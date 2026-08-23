from pages.base_page import BasePage
from utils.data_generator import DataGenerator


class PIMPage(BasePage):
    ADD_BUTTON = "button:has-text('Add')"
    FIRST_NAME = "input[name='firstName']"
    LAST_NAME = "input[name='lastName']"
    EMPLOYEE_ID = "div.oxd-input-group:has(label:has-text('Employee Id')) input"
    SAVE_BUTTON = "button[type='submit']"
    SUCCESS_TOAST = "div.oxd-toast--success"
    # Fix: use more specific search input
    SEARCH_NAME_INPUT = "input[placeholder*='Type for hints']"
    SEARCH_BUTTON = "button[type='submit']"
    DELETE_ICON = "i.oxd-icon.bi-trash"
    CONFIRM_DELETE = "button:has-text('Yes, Delete')"
    EDIT_ICON = "i.oxd-icon.bi-pencil-fill"
    MIDDLE_NAME = "input[name='middleName']"

    def navigate_to_pim(self):
        self.navigate_to(self.config.BASE_URL + "/pim/viewEmployeeList")
        return self

    def add_employee(self, first_name: str = None, last_name: str = None, middle_name: str = "") -> str:
        if not first_name:
            first_name = DataGenerator.generate_first_name()
        if not last_name:
            last_name = DataGenerator.generate_last_name()

        self.click(self.ADD_BUTTON)
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        if middle_name:
            self.fill(self.MIDDLE_NAME, middle_name)
        emp_id = self.page.locator(self.EMPLOYEE_ID).input_value()
        self.click(self.SAVE_BUTTON)
        self.page.wait_for_timeout(5000)
        self.logger.info(f"Employee added: {first_name} {last_name} (ID: {emp_id})")
        return emp_id

    def search_employee(self, name: str):
        # Clear and fill search
        self.page.locator(self.SEARCH_NAME_INPUT).first.clear()
        self.page.locator(self.SEARCH_NAME_INPUT).first.fill(name)
        self.page.wait_for_timeout(1000)
        # Press Enter to search
        self.page.keyboard.press("Enter")
        self.page.wait_for_timeout(4000)
        return self

    def delete_employee(self):
        self.click(self.DELETE_ICON)
        self.click(self.CONFIRM_DELETE)
        self.page.wait_for_timeout(3000)
        return self

    def edit_employee(self, field: str, value: str):
        self.click(self.EDIT_ICON)
        self.fill(f"input[name='{field}']", value)
        self.click(self.SAVE_BUTTON)
        self.page.wait_for_timeout(3000)
        return self

    def is_employee_in_list(self, name: str) -> bool:
        # Check if any table row contains the name
        return self.is_visible(f"div.oxd-table-body:has-text('{name}')", timeout=5000)
