from playwright.sync_api import sync_playwright
from config.settings import BASE_URL, captcha_text, usename, password ,error_message
from pages.Login_page import Loginpage
from utils.logger import Logger

logger = Logger(__name__)

def test_verify_login_page_elements_visible(browser):
    """Test: Verify login page elements are visible"""
    # Create a new browser context and page
    context = browser.new_context()
    page = context.new_page()   
    try:
        logger.info("Test: Check if all login elements are visible")
        # Initialize the Loginpage object
        login_page = Loginpage(page)
        
        # Navigate to login page
        logger.info("Navigating to login page...")
        login_page.navigate_to_login()
        logger.info(f"✓ Successfully navigated to: {page.url}")
        
        # Check if elements are visible
        assert login_page.is_username_visible()
        assert login_page.is_password_visible()
        assert login_page.is_login_button_visible()
        assert login_page.is_captcha_visible()
        logger.info("✓ All login elements are visible")
        
    except Exception as e:
        logger.error(f"✗ Test FAILED with error: {str(e)}")
        raise
    finally:
        # Close the context after the test
        context.close()
        logger.info("Test completed and browser closed")
def test_verify_login(browser):
    """Test: Verify user can successfully login"""
    # Create a new browser context and page
    context = browser.new_context()
    page = context.new_page()
    
    try:
        logger.info("=" * 50)
        logger.info("Starting login test")
        logger.info(f"Target URL: {BASE_URL}")
        logger.info("=" * 50)
        
        # Initialize the Loginpage object
        login_page = Loginpage(page)
        
        # Navigate to login page
        logger.info("Navigating to login page...")
        login_page.navigate_to_login()
        logger.info(f"✓ Successfully navigated to: {page.url}")
        
        # Perform login using the credentials from settings
        logger.info(f"Logging in with username: {usename}")
        login_page.enter_username(usename)
        logger.info("✓ Username entered")
        
        login_page.enter_password(password)
        logger.info("✓ Password entered")
        
        login_page.enter_captcha(captcha_text)
        logger.info("✓ Captcha entered")
        
        logger.info("Clicking login button...")
        login_page.click_login()
        logger.info("✓ Login button clicked")
        
        # Wait for page to fully load after login
        page.wait_for_load_state("networkidle")
        logger.info("✓ Page fully loaded after login")
        
        # Pause browser execution - allows you to interact and see what's happening
        logger.info("Browser paused - you can now interact with the page")
        logger.info(f"Current URL: {page.url}") 
        logger.info(f"Page Title: {page.title()}")
        # page.pause()
        
        # Add assertions here to verify successful login
        logger.info(f"Final URL: {page.url}")
        assert page.url in 'https://scrubqa.trubloqxt.net/dashboard/' 
        logger.info("✓ Login test PASSED - User successfully logged in")
        
    except Exception as e:
        logger.error(f"✗ Test FAILED with error: {str(e)}")
        logger.error(f"Current URL: {page.url}")
        logger.error(f"Page title: {page.title()}")
        raise
    finally:
        # Close the context after the test
        context.close()
        logger.info("Test completed and browser closed")

def test_verify_login_with_invalid_credentials(browser):
    """Test: Verify login fails with invalid credentials"""
    # Create a new browser context and page
    context = browser.new_context()
    page = context.new_page()
    
    try:
        logger.info("Test: Verify login fails with invalid credentials")
        # Initialize the Loginpage object
        login_page = Loginpage(page)
        
        # Attempt login with invalid credentials
        logger.info("Attempting login with invalid credentials...")
        login_page.login_with_invalid_credentials()
        
        # Wait for error message to appear
        page.wait_for_selector(login_page.error_message, timeout=5000)
        logger.info("✓ Error message appeared as expected")
        
        # Assert that error message is visible
        assert login_page.is_error_message_visible()
        logger.info("✓ Login failed as expected with invalid credentials")

        assert login_page.get_error_message_text()== error_message
        
    except Exception as e:
        logger.error(f"✗ Test FAILED with error: {str(e)}")
        raise
    finally:
        # Close the context after the test  
        context.close()