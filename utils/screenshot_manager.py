import os
import datetime
from pathlib import Path
from config.config import Config


class ScreenshotManager:
    def __init__(self):
        self.config = Config()
        self.base_dir = Path(self.config.SCREENSHOT_DIR)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def capture(self, page, step_name: str, test_name: str = "general"):
        """Capture screenshot during test execution"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{step_name}_{timestamp}.png"
        filepath = self.base_dir / filename
        page.screenshot(path=str(filepath), full_page=True)
        return str(filepath)

    def capture_failure(self, page, test_name: str):
        """Capture screenshot on test failure"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"FAILURE_{test_name}_{timestamp}.png"
        filepath = self.base_dir / filename
        page.screenshot(path=str(filepath), full_page=True)
        print(f"\n📸 Screenshot saved: {filepath}")
        return str(filepath)

    def capture_element(self, page, selector: str, test_name: str):
        """Capture specific element"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_element_{timestamp}.png"
        filepath = self.base_dir / filename
        page.locator(selector).screenshot(path=str(filepath))
        return str(filepath)
