import pytest
from playwright.sync_api import sync_playwright
from config.config import Config
from pages.login_page import LoginPage
from utils.screenshot_manager import ScreenshotManager
from utils.logger import get_logger

config = Config()
logger = get_logger("conftest")


@pytest.fixture(scope="session")
def browser():
    """Launch browser once per session"""
    with sync_playwright() as p:
        browser_type = getattr(p, config.BROWSER)
        browser = browser_type.launch(
            headless=config.HEADLESS,
            args=["--disable-gpu", "--no-sandbox"]
        )
        logger.info(f"Browser {config.BROWSER} launched")
        yield browser
        browser.close()
        logger.info("Browser closed")


@pytest.fixture(scope="function")
def page(browser):
    """New context + page for each test"""
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        record_video_dir="reports/videos/" if not config.HEADLESS else None
    )
    page = context.new_page()
    page.set_default_timeout(config.TIMEOUT)
    yield page
    context.close()


@pytest.fixture(scope="function")
def logged_in_page(page):
    """Pre-authenticated page"""
    login = LoginPage(page)
    login.open().login_as_admin()
    yield page


@pytest.fixture(scope="function", autouse=True)
def screenshot_on_failure(request, page):
    """Auto screenshot on test failure"""
    yield
    # Check if test failed
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        screenshot_mgr = ScreenshotManager()
        test_name = request.node.name
        screenshot_mgr.capture_failure(page, test_name)
        logger.error(f"Test failed: {test_name}. Screenshot captured.")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture test result for screenshot_on_failure"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
