# Configuration settings for the Playwright tests

BASE_URL = "https://scrubqa.trubloqxt.net/signin/"
TIMEOUT = 30000  # Timeout for actions in milliseconds
HEADLESS = False  # Run browser in headless mode
browser_name = "chromium"  # Options: chromium, firefox, webkit
captcha_text = "QWERTY"  # Placeholder for captcha text, replace with actual value if needed
usename = "superadmin"  # Placeholder for username, replace with actual value if needed
password = "Tanla@123"
invalid_username = "invalid_user"  # Placeholder for invalid username, replace with actual value if needed
invalid_password = "invalid_pass"
error_message = "Invalid Credentials"  # Expected error message for invalid login attempts


