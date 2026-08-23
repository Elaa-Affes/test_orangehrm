from playwright.sync_api import Page
from config.config import Config
from utils.screenshot_manager import ScreenshotManager
from utils.logger import get_logger


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.config = Config()
        self.screenshot = ScreenshotManager()
        self.logger = get_logger(self.__class__.__name__)

    def navigate_to(self, url: str):
        self.logger.info(f"Navigating to: {url}")
        self.page.goto(url, wait_until="networkidle", timeout=90000)
        self.page.wait_for_timeout(3000)
        self.screenshot.capture(self.page, "navigation")

    def click(self, selector: str, timeout: int = 60000):
        self.logger.info(f"Clicking element: {selector}")
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)
            self.page.locator(selector).first.click()
        except:
            self.page.locator(selector).first.click(force=True)
        self.page.wait_for_timeout(2000)

    def fill(self, selector: str, value: str):
        self.logger.info(f"Filling {selector}")
        self.page.locator(selector).first.clear()
        self.page.locator(selector).first.fill(value)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).first.inner_text()

    def is_visible(self, selector: str, timeout: int = 5000) -> bool:
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)
            return True
        except:
            return False

    def wait_for_load(self):
        self.page.wait_for_load_state("networkidle", timeout=90000)

    def get_title(self) -> str:
        return self.page.title()

    def wait_for_element(self, selector: str, timeout: int = 60000):
        self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)
