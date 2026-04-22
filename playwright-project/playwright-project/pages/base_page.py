class BasePage:
    def __init__(self, page):
        self.page = page
        self.timeout = 100 # 10 seconds default timeout

    def navigate(self, url):
        """Navigate to URL and wait for page to load"""
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")
    def is_element_visible(self, selector):
        """Check if an element is visible on the page"""
        try:
            self.page.wait_for_selector(selector, timeout=self.timeout)
            return self.page.is_visible(selector)
        except:
            return False

    def click(self, selector):
        """Click an element"""
        self.page.wait_for_selector(selector, timeout=self.timeout)
        self.page.click(selector)

    def fill(self, selector, value):
        """Fill an input field"""
        self.page.wait_for_selector(selector, timeout=self.timeout)
        self.page.fill(selector, value)

    def get_text(self, selector):
        """Get text content of an element"""
        self.page.wait_for_selector(selector, timeout=self.timeout)
        error_text= self.page.text_content(selector)
        error_text = error_text.strip() if error_text else ""
        return error_text