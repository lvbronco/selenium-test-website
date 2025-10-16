"""
Comprehensive test suite for form validation scenarios
"""
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class TestFormValidation:
    """Test class for form validation scenarios"""
    
    def test_valid_form_submission(self, form_page, form_helper, wait):
        """Test valid form submission leads to success page"""
        # Fill form with valid data
        form_helper.fill_form(
            name="John Doe",
            email="john@example.com", 
            phone="1234567890",
            message="This is a valid test message with more than 10 characters"
        )
        
        # Submit form
        form_helper.submit_form()
        
        # Wait for redirect to success page
        wait.until(EC.url_contains("/success"))
        
        # Verify we're on success page
        assert form_helper.is_on_success_page()
        assert "Form Submitted Successfully" in form_page.page_source
    
    def test_empty_form_submission(self, form_page, form_helper):
        """Test submitting empty form shows all error messages"""
        # Submit empty form
        form_helper.submit_form()
        
        # Check all error messages appear
        errors = form_helper.get_all_errors()
        
        assert "name" in errors
        assert "email" in errors  
        assert "phone" in errors
        assert "message" in errors
        
        # Verify error message content
        assert "required" in errors["name"].lower()
        assert "required" in errors["email"].lower()
        assert "required" in errors["phone"].lower()
        assert "required" in errors["message"].lower()
    
    def test_invalid_email(self, form_page, form_helper):
        """Test invalid email format shows error"""
        # Fill form with invalid email
        form_helper.fill_form(
            name="John Doe",
            email="invalid-email",
            phone="1234567890", 
            message="This is a valid test message"
        )
        
        form_helper.submit_form()
        
        # Check email error appears
        assert form_helper.has_error("email")
        assert "valid email" in form_helper.get_error_message("email").lower()
    
    def test_invalid_phone(self, form_page, form_helper):
        """Test invalid phone format shows error"""
        # Fill form with invalid phone
        form_helper.fill_form(
            name="John Doe",
            email="john@example.com",
            phone="123",  # Too short
            message="This is a valid test message"
        )
        
        form_helper.submit_form()
        
        # Check phone error appears
        assert form_helper.has_error("phone")
        assert "valid phone" in form_helper.get_error_message("phone").lower()
    
    def test_short_message(self, form_page, form_helper):
        """Test message less than 10 characters shows error"""
        # Fill form with short message
        form_helper.fill_form(
            name="John Doe",
            email="john@example.com",
            phone="1234567890",
            message="Short"  # Less than 10 characters
        )
        
        form_helper.submit_form()
        
        # Check message error appears
        assert form_helper.has_error("message")
        assert "10 characters" in form_helper.get_error_message("message")
    
    def test_short_name(self, form_page, form_helper):
        """Test name less than 2 characters shows error"""
        # Fill form with short name
        form_helper.fill_form(
            name="J",  # Less than 2 characters
            email="john@example.com",
            phone="1234567890",
            message="This is a valid test message"
        )
        
        form_helper.submit_form()
        
        # Check name error appears
        assert form_helper.has_error("name")
        assert "2 characters" in form_helper.get_error_message("name")
    
    def test_clear_button(self, form_page, form_helper):
        """Test clear button empties the form"""
        # Fill form with data
        form_helper.fill_form(
            name="John Doe",
            email="john@example.com",
            phone="1234567890",
            message="This is a test message"
        )
        
        # Verify form has data
        form_data = form_helper.get_form_data()
        assert form_data["name"] == "John Doe"
        assert form_data["email"] == "john@example.com"
        
        # Click clear button
        form_helper.clear_form()
        
        # Verify form is empty
        form_data = form_helper.get_form_data()
        assert form_data["name"] == ""
        assert form_data["email"] == ""
        assert form_data["phone"] == ""
        assert form_data["message"] == ""
    
    def test_multiple_validation_errors(self, form_page, form_helper):
        """Test multiple invalid fields show multiple errors"""
        # Fill form with multiple invalid fields
        form_helper.fill_form(
            name="J",  # Too short
            email="invalid-email",  # Invalid format
            phone="123",  # Too short
            message="Short"  # Too short
        )
        
        form_helper.submit_form()
        
        # Check multiple errors appear
        errors = form_helper.get_all_errors()
        assert len(errors) >= 4  # All fields should have errors
        
        # Verify specific error messages
        assert "name" in errors
        assert "email" in errors
        assert "phone" in errors
        assert "message" in errors
    
    def test_valid_phone_formats(self, form_page, form_helper, wait):
        """Test various valid phone number formats"""
        valid_phones = [
            "1234567890",
            "123-456-7890", 
            "123 456 7890",
            "(123) 456-7890"
        ]
        
        for phone in valid_phones:
            # Navigate to form page for each test
            form_page.get("http://localhost:3000")
            
            # Fill form with valid phone format
            form_helper.fill_form(
                name="John Doe",
                email="john@example.com",
                phone=phone,
                message="This is a valid test message"
            )
            
            form_helper.submit_form()
            
            # Wait for success page
            wait.until(EC.url_contains("/success"))
            assert form_helper.is_on_success_page()
    
    def test_real_time_validation(self, form_page, form_helper):
        """Test real-time validation on field blur"""
        # Test name validation
        form_helper.fill_name("J")  # Too short
        form_helper.fill_email("test@example.com")  # Trigger blur on name
        assert form_helper.has_error("name")
        
        # Fix name
        form_helper.fill_name("John Doe")
        form_helper.fill_email("test@example.com")  # Trigger blur
        assert not form_helper.has_error("name")
        
        # Test email validation
        form_helper.fill_email("invalid-email")
        form_helper.fill_phone("1234567890")  # Trigger blur on email
        assert form_helper.has_error("email")
        
        # Fix email
        form_helper.fill_email("test@example.com")
        form_helper.fill_phone("1234567890")  # Trigger blur
        assert not form_helper.has_error("email")
    
    def test_form_persistence_on_validation_error(self, form_page, form_helper):
        """Test that form data persists when validation errors occur"""
        # Fill form with some valid and some invalid data
        form_helper.fill_form(
            name="John Doe",  # Valid
            email="invalid-email",  # Invalid
            phone="1234567890",  # Valid
            message="Short"  # Invalid
        )
        
        form_helper.submit_form()
        
        # Check that valid data is still there
        form_data = form_helper.get_form_data()
        assert form_data["name"] == "John Doe"
        assert form_data["phone"] == "1234567890"
        
        # Check that invalid data is still there
        assert form_data["email"] == "invalid-email"
        assert form_data["message"] == "Short"
    
    def test_success_page_elements(self, form_page, form_helper, wait):
        """Test success page has expected elements"""
        # Submit valid form
        form_helper.fill_form(
            name="John Doe",
            email="john@example.com",
            phone="1234567890",
            message="This is a valid test message"
        )
        form_helper.submit_form()
        
        # Wait for success page
        wait.until(EC.url_contains("/success"))
        
        # Check success page elements
        assert "Form Submitted Successfully" in form_page.page_source
        assert "Submit Another Form" in form_page.page_source
        
        # Check return link exists
        return_link = form_page.find_element("id", "return-link")
        assert return_link.get_attribute("href") == "http://localhost:3000/"
