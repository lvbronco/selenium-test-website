"""
Pytest configuration and fixtures for Selenium Test Suite
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the test website"""
    return "http://localhost:3000"


@pytest.fixture(scope="function")
def driver():
    """WebDriver fixture with Chrome browser"""
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in headless mode for CI/CD
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # Fix for macOS ChromeDriver issue
    driver_path = ChromeDriverManager().install()
    # Ensure we're using the actual chromedriver executable, not THIRD_PARTY_NOTICES
    if "THIRD_PARTY_NOTICES" in driver_path:
        import os
        driver_dir = os.path.dirname(driver_path)
        driver_path = os.path.join(driver_dir, "chromedriver")
    
    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    yield driver
    
    driver.quit()


@pytest.fixture(scope="function")
def wait(driver):
    """WebDriverWait fixture with 10 second timeout"""
    return WebDriverWait(driver, 10)


@pytest.fixture(scope="function")
def form_page(driver, base_url):
    """Navigate to the form page"""
    driver.get(base_url)
    return driver


class FormHelper:
    """Helper class for form interactions"""
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
    
    def fill_name(self, name):
        """Fill the name field"""
        name_input = self.driver.find_element("id", "name-input")
        name_input.clear()
        name_input.send_keys(name)
    
    def fill_email(self, email):
        """Fill the email field"""
        email_input = self.driver.find_element("id", "email-input")
        email_input.clear()
        email_input.send_keys(email)
    
    def fill_phone(self, phone):
        """Fill the phone field"""
        phone_input = self.driver.find_element("id", "phone-input")
        phone_input.clear()
        phone_input.send_keys(phone)
    
    def fill_message(self, message):
        """Fill the message field"""
        message_input = self.driver.find_element("id", "message-input")
        message_input.clear()
        message_input.send_keys(message)
    
    def fill_form(self, name="", email="", phone="", message=""):
        """Fill all form fields"""
        self.fill_name(name)
        self.fill_email(email)
        self.fill_phone(phone)
        self.fill_message(message)
    
    def submit_form(self):
        """Submit the form by triggering the form submission event"""
        self.driver.execute_script("document.getElementById('test-form').dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));")
    
    def clear_form(self):
        """Clear the form using JavaScript"""
        self.driver.execute_script("document.getElementById('test-form').reset();")
    
    def get_error_message(self, field):
        """Get error message for a specific field"""
        error_element = self.driver.find_element("id", f"{field}-error")
        return error_element.text.strip()
    
    def has_error(self, field):
        """Check if a field has an error message"""
        error_text = self.get_error_message(field)
        return len(error_text) > 0
    
    def get_all_errors(self):
        """Get all error messages"""
        errors = {}
        for field in ["name", "email", "phone", "message"]:
            if self.has_error(field):
                errors[field] = self.get_error_message(field)
        return errors
    
    def is_on_success_page(self):
        """Check if currently on success page"""
        return "/success" in self.driver.current_url
    
    def get_form_data(self):
        """Get current form data"""
        return {
            "name": self.driver.find_element("id", "name-input").get_attribute("value"),
            "email": self.driver.find_element("id", "email-input").get_attribute("value"),
            "phone": self.driver.find_element("id", "phone-input").get_attribute("value"),
            "message": self.driver.find_element("id", "message-input").get_attribute("value")
        }


@pytest.fixture(scope="function")
def form_helper(driver, wait):
    """Form helper fixture"""
    return FormHelper(driver, wait)
