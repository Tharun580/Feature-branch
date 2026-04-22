import pytest
from config.settings import BASE_URL
from utils.logger import Logger

logger = Logger(__name__)

def test_page_loading(browser):
    """Diagnostic Test: Check if browser can load the login page"""
    context = browser.new_context()
    page = context.new_page()
    
    try:
        logger.info("=" * 60)
        logger.info("DIAGNOSTIC TEST: Page Loading Check")
        logger.info("=" * 60)
        
        logger.info(f"Attempting to navigate to: {BASE_URL}")
        page.goto(BASE_URL, wait_until="networkidle")
        
        logger.info(f"✓ Page loaded successfully!")
        logger.info(f"Current URL: {page.url}")
        logger.info(f"Page Title: {page.title()}")
        logger.info(f"Page Status: OK (page is not blank)")
        
        # Check if page has content
        page_content = page.content()
        if len(page_content) > 100:
            logger.info(f"✓ Page has content ({len(page_content)} characters)")
        else:
            logger.warning("⚠ Page content is very small - might be loading")
        
        # Check if login elements exist
        try:
            page.wait_for_selector("//input[@id='id_vcUsername']", timeout=5000)
            logger.info("✓ Username input field found on page")
        except:
            logger.warning("⚠ Username field not found")
        
        try:
            page.wait_for_selector("//input[@id='id_vcPassword']", timeout=5000)
            logger.info("✓ Password input field found on page")
        except:
            logger.warning("⚠ Password field not found")
        
        # Pause so you can see the page
        logger.info("\nBrowser paused - Check if page is loaded correctly")
        logger.info("Press Enter in terminal to continue...")
        page.pause()
        
        logger.info("=" * 60)
        logger.info("✓ DIAGNOSTIC TEST PASSED")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.error(f"✗ DIAGNOSTIC TEST FAILED")
        logger.error(f"Error: {str(e)}")
        logger.error(f"This means the browser cannot reach the URL")
        raise
    finally:
        context.close()
