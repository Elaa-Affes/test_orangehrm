import os
from dataclasses import dataclass


@dataclass
class Config:
    BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php"
    USERNAME = "Admin"
    PASSWORD = "admin123"

    TIMEOUT = 90000  # 90s - OrangeHRM demo is extremely slow
    IMPLICIT_WAIT = 15000

    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
    BROWSER = os.getenv("BROWSER", "chromium")

    SCREENSHOT_ON_FAILURE = True
    SCREENSHOT_DIR = "reports/screenshots"
    JENKINS_REPORT_DIR = "reports/html_reports"
