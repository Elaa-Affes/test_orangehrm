from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    LOGIN_BUTTON = "button[type='submit']"
    ERROR_MESSAGE = "p.oxd-alert-content-text"
    DASHBOARD_HEADER = "h6.oxd-text--h6"
    PROFILE_DROPDOWN = "span.oxd-userdropdown-tab"
    LOGOUT_LINK = "a:has-text('Logout')"
    FORGOT_PASSWORD_LINK = "p.oxd-text:has-text('Forgot your password?')"
    RESET_PASSWORD_BUTTON = "button[type='submit']"
    RESET_SUCCESS = "h6.oxd-text--h6"

    def open(self):
        self.navigate_to(self.config.BASE_URL + "/auth/login")
        return self

    def login(self, username: str, password: str):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        self.page.wait_for_timeout(5000)
        return self

    def login_as_admin(self):
        return self.login(self.config.USERNAME, self.config.PASSWORD)

    def is_login_successful(self) -> bool:
        return self.is_visible(self.DASHBOARD_HEADER, timeout=15000)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def logout(self):
        self.click(self.PROFILE_DROPDOWN)
        self.click(self.LOGOUT_LINK)
        self.page.wait_for_timeout(3000)
        return self

    def is_on_login_page(self) -> bool:
        return self.is_visible(self.LOGIN_BUTTON, timeout=5000)

    def click_forgot_password(self):
        self.click(self.FORGOT_PASSWORD_LINK)
        return self

    def reset_password(self, username: str):
        self.fill(self.USERNAME_INPUT, username)
        self.click(self.RESET_PASSWORD_BUTTON)
        self.page.wait_for_timeout(3000)
        return self

    def is_reset_successful(self) -> bool:
        return self.is_visible(self.RESET_SUCCESS, timeout=5000)
