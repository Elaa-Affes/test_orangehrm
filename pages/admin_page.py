from pages.base_page import BasePage
from utils.data_generator import DataGenerator


class AdminPage(BasePage):
    ADD_BUTTON = "button:has-text('Add')"
    # Simpler dropdown selectors
    USER_ROLE_DROPDOWN = "(//div[contains(@class,'oxd-select-wrapper')])[1]"
    STATUS_DROPDOWN = "(//div[contains(@class,'oxd-select-wrapper')])[2]"
    EMPLOYEE_NAME = "input[placeholder*='Type for hints']"
    USERNAME = "div.oxd-input-group:has(label:has-text('Username')) input"
    PASSWORD = "div.oxd-input-group:has(label:has-text('Password')) input"
    CONFIRM_PASSWORD = "div.oxd-input-group:has(label:has-text('Confirm Password')) input"
    SAVE_BUTTON = "button[type='submit']"
    SUCCESS_TOAST = "div.oxd-toast--success"
    SEARCH_USERNAME = "div.oxd-input-group:has(label:has-text('Username')) input"
    SEARCH_BUTTON = "button[type='submit']"
    DELETE_ICON = "i.oxd-icon.bi-trash"
    CONFIRM_DELETE = "button:has-text('Yes, Delete')"
    EDIT_ICON = "i.oxd-icon.bi-pencil-fill"

    def navigate_to_admin(self):
        self.navigate_to(self.config.BASE_URL + "/admin/viewSystemUsers")
        return self

    def add_user(self, employee_name: str, username: str = None, password: str = "Admin@123", role: str = "Admin"):
        if not username:
            username = DataGenerator.generate_username()

        self.click(self.ADD_BUTTON)
        self.page.wait_for_timeout(2000)

        # Select User Role using XPath
        self.page.locator(self.USER_ROLE_DROPDOWN).click()
        self.page.wait_for_timeout(500)
        self.page.locator(f"div[role='option']:has-text('{role}')").click()

        # Select Status
        self.page.locator(self.STATUS_DROPDOWN).click()
        self.page.wait_for_timeout(500)
        self.page.locator("div[role='option']:has-text('Enabled')").click()

        # Fill employee name
        self.page.locator(self.EMPLOYEE_NAME).first.fill(employee_name)
        self.page.wait_for_timeout(2000)
        self.page.keyboard.press("ArrowDown")
        self.page.keyboard.press("Enter")

        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.fill(self.CONFIRM_PASSWORD, password)
        self.click(self.SAVE_BUTTON)
        self.page.wait_for_timeout(5000)
        self.logger.info(f"User added: {username}")
        return username

    def search_user(self, username: str):
        self.fill(self.SEARCH_USERNAME, username)
        self.click(self.SEARCH_BUTTON)
        self.page.wait_for_timeout(4000)
        return self

    def delete_user(self):
        self.click(self.DELETE_ICON)
        self.click(self.CONFIRM_DELETE)
        self.page.wait_for_timeout(3000)
        return self

    def edit_user_role(self, new_role: str):
        self.click(self.EDIT_ICON)
        self.page.wait_for_timeout(1000)
        self.page.locator(self.USER_ROLE_DROPDOWN).click()
        self.page.wait_for_timeout(500)
        self.page.locator(f"div[role='option']:has-text('{new_role}')").click()
        self.click(self.SAVE_BUTTON)
        self.page.wait_for_timeout(3000)
        return self

    def is_user_in_list(self, username: str) -> bool:
        return self.is_visible(f"div.oxd-table-body:has-text('{username}')", timeout=5000)
