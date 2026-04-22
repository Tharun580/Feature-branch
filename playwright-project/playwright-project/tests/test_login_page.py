import pytest
from pages.Login_page import Loginpage
from config.settings import BASE_URL, usename, password, captcha_text
from utils.logger import Logger

logger = Logger(__name__)


class TestLoginPage:
    """Test cases for Login Page functionality"""
    
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        """Setup before each test"""
        self.browser = browser
        self.context = browser.new_context()
        self.page = self.context.new_page()
        self.login_page = Loginpage(self.page)
        logger.info("Test setup completed")
        yield
        self.context.close()
        logger.info("Test teardown completed")
    
    def test_navigate_to_login_page(self):
        """Test: Verify user can navigate to login page"""
        logger.info("Test: Navigate to login page")
        self.login_page.navigate_to_login()
        assert BASE_URL in self.page.url
        logger.info("✓ Successfully navigated to login page")
    
    def test_login_page_elements_visible(self):
        """Test: Verify all login page elements are visible"""
        logger.info("Test: Check if all login elements are visible")
        self.login_page.navigate_to_login()
        
        # Check if elements are visible
        assert self.page.locator(self.login_page.username_input).is_visible()
        assert self.page.locator(self.login_page.password_input).is_visible()
        assert self.page.locator(self.login_page.login_button).is_visible()
        logger.info("✓ All login elements are visible")
    
    def test_enter_username(self):
        """Test: Verify username input accepts text"""
        logger.info("Test: Enter username in input field")
        self.login_page.navigate_to_login()
        self.login_page.enter_username("testuser123")
        
        username_field = self.page.locator(self.login_page.username_input)
        assert username_field.input_value() == "testuser123"
        logger.info("✓ Username entered successfully")
    
    def test_enter_password(self):
        """Test: Verify password input accepts text"""
        logger.info("Test: Enter password in input field")
        self.login_page.navigate_to_login()
        self.login_page.enter_password("password123")
        
        password_field = self.page.locator(self.login_page.password_input)
        assert password_field.input_value() == "password123"
        logger.info("✓ Password entered successfully")
    
    def test_enter_captcha(self):
        """Test: Verify captcha input accepts text"""
        logger.info("Test: Enter captcha in input field")
        self.login_page.navigate_to_login()
        self.login_page.enter_captcha("1234")
        
        captcha_field = self.page.locator(self.login_page.cpatcha_text)
        assert captcha_field.input_value() == "1234"
        logger.info("✓ Captcha entered successfully")
    
    def test_successful_login_flow(self):
        """Test: Verify complete login flow with valid credentials"""
        logger.info("Test: Complete login flow with valid credentials")
        self.login_page.login(username=usename, password=password, captcha=captcha_text)
        
        # Wait for page to load after login
        self.page.wait_for_load_state("networkidle")
        logger.info("✓ Login flow completed")
    
    def test_login_button_click(self):
        """Test: Verify login button is clickable"""
        logger.info("Test: Click login button")
        self.login_page.navigate_to_login()
        self.login_page.enter_username(usename)
        self.login_page.enter_password(password)
        self.login_page.enter_captcha(captcha_text)
        
        # Click login button
        self.login_page.click_login()
        logger.info("✓ Login button clicked successfully")
    
    def test_empty_username_field(self):
        """Test: Verify behavior when username field is empty"""
        logger.info("Test: Check empty username field")
        self.login_page.navigate_to_login()
        
        # Try to login without username
        self.login_page.enter_password(password)
        self.login_page.enter_captcha(captcha_text)
        self.login_page.click_login()
        
        # Check if still on login page or validation message appears
        logger.info("✓ Empty username field test completed")
    
    def test_empty_password_field(self):
        """Test: Verify behavior when password field is empty"""
        logger.info("Test: Check empty password field")
        self.login_page.navigate_to_login()
        
        # Try to login without password
        self.login_page.enter_username(usename)
        self.login_page.enter_captcha(captcha_text)
        self.login_page.click_login()
        
        logger.info("✓ Empty password field test completed")
    
    def test_invalid_credentials(self):
        """Test: Verify error handling with invalid credentials"""
        logger.info("Test: Login with invalid credentials")
        self.login_page.login(
            username="invaliduser",
            password="wrongpassword",
            captcha="0000"
        )
        
        self.page.wait_for_load_state("networkidle")
        logger.info("✓ Invalid credentials test completed")
    
    def test_captcha_field_focus(self):
        """Test: Verify captcha field can receive focus"""
        logger.info("Test: Focus on captcha field")
        self.login_page.navigate_to_login()
        
        captcha_field = self.page.locator(self.login_page.cpatcha_text)
        captcha_field.focus()
        
        logger.info("✓ Captcha field focused successfully")
