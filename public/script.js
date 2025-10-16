// Selenium Test Website - Client-side Validation

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('test-form');
    const nameInput = document.getElementById('name-input');
    const emailInput = document.getElementById('email-input');
    const phoneInput = document.getElementById('phone-input');
    const messageInput = document.getElementById('message-input');
    const submitBtn = document.getElementById('submit-btn');
    const clearBtn = document.getElementById('clear-btn');
    const statusDiv = document.getElementById('form-status');

    // Validation functions
    function validateName(name) {
        return name.trim().length >= 2;
    }

    function validateEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    function validatePhone(phone) {
        const phoneRegex = /^[\d\s\-\(\)]+$/;
        const digitsOnly = phone.replace(/\D/g, '');
        return phoneRegex.test(phone) && digitsOnly.length >= 10;
    }

    function validateMessage(message) {
        return message.trim().length >= 10;
    }

    // Display error message
    function showError(fieldName, message) {
        const errorDiv = document.getElementById(fieldName + '-error');
        errorDiv.textContent = message;
        errorDiv.style.display = 'block';
        
        const input = document.getElementById(fieldName + '-input');
        input.style.borderColor = '#e74c3c';
    }

    // Clear error message
    function clearError(fieldName) {
        const errorDiv = document.getElementById(fieldName + '-error');
        errorDiv.textContent = '';
        errorDiv.style.display = 'none';
        
        const input = document.getElementById(fieldName + '-input');
        input.style.borderColor = '#ddd';
    }

    // Clear all errors
    function clearAllErrors() {
        ['name', 'email', 'phone', 'message'].forEach(clearError);
        statusDiv.textContent = '';
        statusDiv.className = 'status-message';
    }

    // Real-time validation
    nameInput.addEventListener('blur', function() {
        if (this.value.trim() && !validateName(this.value)) {
            showError('name', 'Name must be at least 2 characters');
        } else {
            clearError('name');
        }
    });

    emailInput.addEventListener('blur', function() {
        if (this.value.trim() && !validateEmail(this.value)) {
            showError('email', 'Please enter a valid email address');
        } else {
            clearError('email');
        }
    });

    phoneInput.addEventListener('blur', function() {
        if (this.value.trim() && !validatePhone(this.value)) {
            showError('phone', 'Please enter a valid phone number (at least 10 digits)');
        } else {
            clearError('phone');
        }
    });

    messageInput.addEventListener('blur', function() {
        if (this.value.trim() && !validateMessage(this.value)) {
            showError('message', 'Message must be at least 10 characters');
        } else {
            clearError('message');
        }
    });

    // Form submission
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        clearAllErrors();

        const name = nameInput.value.trim();
        const email = emailInput.value.trim();
        const phone = phoneInput.value.trim();
        const message = messageInput.value.trim();

        let hasErrors = false;

        // Validate all fields
        if (!name) {
            showError('name', 'Name is required');
            hasErrors = true;
        } else if (!validateName(name)) {
            showError('name', 'Name must be at least 2 characters');
            hasErrors = true;
        }

        if (!email) {
            showError('email', 'Email is required');
            hasErrors = true;
        } else if (!validateEmail(email)) {
            showError('email', 'Please enter a valid email address');
            hasErrors = true;
        }

        if (!phone) {
            showError('phone', 'Phone is required');
            hasErrors = true;
        } else if (!validatePhone(phone)) {
            showError('phone', 'Please enter a valid phone number (at least 10 digits)');
            hasErrors = true;
        }

        if (!message) {
            showError('message', 'Message is required');
            hasErrors = true;
        } else if (!validateMessage(message)) {
            showError('message', 'Message must be at least 10 characters');
            hasErrors = true;
        }

        if (hasErrors) {
            statusDiv.textContent = 'Please fix the errors above';
            statusDiv.className = 'status-message error';
            return;
        }

        // If validation passes, submit the form
        statusDiv.textContent = 'Submitting form...';
        statusDiv.className = 'status-message';
        
        // Submit form to server
        fetch('/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: new URLSearchParams({
                name: name,
                email: email,
                phone: phone,
                message: message
            })
        })
        .then(response => {
            if (response.ok) {
                // Redirect to success page
                window.location.href = '/success';
            } else {
                return response.json();
            }
        })
        .then(data => {
            if (data && data.errors) {
                // Display server-side validation errors
                Object.keys(data.errors).forEach(field => {
                    showError(field, data.errors[field]);
                });
                statusDiv.textContent = 'Please fix the errors above';
                statusDiv.className = 'status-message error';
            }
        })
        .catch(error => {
            console.error('Error:', error);
            statusDiv.textContent = 'An error occurred. Please try again.';
            statusDiv.className = 'status-message error';
        });
    });

    // Clear form
    clearBtn.addEventListener('click', function() {
        form.reset();
        clearAllErrors();
    });

    // Add visual feedback for Selenium testing
    function addTestHighlight(element) {
        element.classList.add('test-highlight');
        setTimeout(() => {
            element.classList.remove('test-highlight');
        }, 1000);
    }

    // Expose functions for Selenium testing
    window.seleniumTestUtils = {
        fillForm: function(name, email, phone, message) {
            nameInput.value = name || '';
            emailInput.value = email || '';
            phoneInput.value = phone || '';
            messageInput.value = message || '';
        },
        submitForm: function() {
            submitBtn.click();
        },
        clearForm: function() {
            clearBtn.click();
        },
        getFormData: function() {
            return {
                name: nameInput.value,
                email: emailInput.value,
                phone: phoneInput.value,
                message: messageInput.value
            };
        },
        hasErrors: function() {
            return document.querySelectorAll('.error-message:not(:empty)').length > 0;
        },
        getErrorMessages: function() {
            const errors = {};
            ['name', 'email', 'phone', 'message'].forEach(field => {
                const errorDiv = document.getElementById(field + '-error');
                if (errorDiv.textContent.trim()) {
                    errors[field] = errorDiv.textContent.trim();
                }
            });
            return errors;
        },
        highlightElement: addTestHighlight
    };
});
