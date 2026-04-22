from playwright.sync_api import sync_playwright
from config.settings import browser_name
import pytest
@pytest.fixture(scope="function")
def browser():
    with sync_playwright() as p:
        if browser_name == "chromium":
            browser = p.chromium.launch(headless=False)
        elif browser_name == "firefox":
            browser = p.firefox.launch(headless=False)
        elif browser_name == "webkit":
            browser = p.webkit.launch(headless=False)
        else:
            raise ValueError(f"Unsupported browser: {browser_name}")
        yield browser
        browser.close()
