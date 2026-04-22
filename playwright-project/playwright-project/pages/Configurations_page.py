from pages.base_page import BasePage
from config.settings import BASE_URL, captcha_text, usename, password, invalid_username, invalid_password 

class Configurationpage(BasePage):
    def __init__(self,page):
        super().__init__(page)
        self.configuration_menu="//span[normalize-space()='SMPP Server']'"
        self.connectivity_page="//span[normalize-space()='Connectivity']'"
        self.add_connctivity_button="//a[normalize-space()='Add']"
