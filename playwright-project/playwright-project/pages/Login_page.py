from pages.base_page import BasePage
from config.settings import BASE_URL, captcha_text, usename, password, invalid_username, invalid_password 

class Loginpage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.username_input = "//input[@id='id_vcUsername']"
        self.password_input = "//input[@id='id_vcPassword']"
        self.cpatcha_text = "#id_captcha_1"
        self.login_button = "//button[@id='login']"
        self.error_message = ".alert.alert-danger.alert-dismissible.message.alert-warning.zindex-overwrite"
    def is_username_visible(self):
        return super().is_element_visible( self.username_input)
    def is_password_visible(self):
        return super().is_element_visible(self.password_input)
    def is_captcha_visible(self):
        return super().is_element_visible(self.cpatcha_text)
    def is_login_button_visible(self):
        return super().is_element_visible(self.login_button)
    def is_error_message_visible(self):
        return super().is_element_visible(self.error_message)
    def get_error_message_text(self):
        return super().get_text(self.error_message)
    def navigate_to_login(self):
        """Navigate to login page"""
        self.navigate(BASE_URL)
    
    def enter_username(self, username):
        """Enter username in the username field"""
        self.fill(self.username_input, username)
    
    def enter_password(self, password):
        """Enter password in the password field"""
        self.fill(self.password_input, password)
    
    def enter_captcha(self, captcha):
        """Enter captcha in the captcha field"""
        self.fill(self.cpatcha_text, captcha)
    
    def click_login(self):
        """Click the login button"""
        self.click(self.login_button)
    
    def login(self, username, password, captcha):
        """Complete login flow - navigate, fill credentials, and click login"""
        self.navigate_to_login()
        self.enter_username(username)
        self.enter_password(password)
        self.enter_captcha(captcha)
        self.click_login()
    def login_with_invalid_credentials(self):
        """Attempt login with invalid credentials to test error handling"""
        self.navigate_to_login()
        self.enter_username(invalid_username)
        self.enter_password(invalid_password)
        self.enter_captcha(captcha_text)  # Use valid captcha for this test
        self.click_login()