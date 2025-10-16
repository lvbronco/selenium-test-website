# Selenium Test Website

A simple web application designed for testing Selenium automation and LambdaTest Tunnel features. This website provides a form submission flow with client-side validation, perfect for automation testing scenarios.

## Features

- **Form Page**: Input fields for name, email, phone, and message with client-side validation
- **Success Page**: Simple success confirmation page
- **Validation**: Client-side and server-side validation with clear error messages
- **Selenium-Friendly**: Predictable element IDs and selectors for easy automation
- **LambdaTest Compatible**: Runs on localhost for tunnel testing

## Quick Start

### Prerequisites
- Node.js (version 14 or higher)
- npm

### Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the server:
   ```bash
   npm start
   ```

4. Open your browser and navigate to `http://localhost:3000`

## Testing Scenarios

### Manual Testing
1. **Valid Submission**: Fill all fields correctly → Success page
2. **Empty Form**: Submit without filling fields → Error messages appear
3. **Invalid Email**: Enter invalid email format → Email error appears
4. **Invalid Phone**: Enter invalid phone number → Phone error appears
5. **Short Message**: Enter message less than 10 characters → Message error appears

### Selenium Automation

#### Element Selectors
- **Name field**: `#name-input`
- **Email field**: `#email-input`
- **Phone field**: `#phone-input`
- **Message field**: `#message-input`
- **Submit button**: `#submit-btn`
- **Clear button**: `#clear-btn`
- **Error messages**: `#name-error`, `#email-error`, `#phone-input`, `#message-error`

#### Sample Selenium Code (Python)
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Initialize driver
driver = webdriver.Chrome()
driver.get("http://localhost:3000")

# Fill form
driver.find_element(By.ID, "name-input").send_keys("John Doe")
driver.find_element(By.ID, "email-input").send_keys("john@example.com")
driver.find_element(By.ID, "phone-input").send_keys("1234567890")
driver.find_element(By.ID, "message-input").send_keys("This is a test message")

# Submit form
driver.find_element(By.ID, "submit-btn").click()

# Check for success page
WebDriverWait(driver, 10).until(
    EC.url_contains("/success")
)
```

#### JavaScript Testing Utilities
The website exposes utility functions for testing:
```javascript
// Fill form programmatically
window.seleniumTestUtils.fillForm("John Doe", "john@example.com", "1234567890", "Test message");

// Submit form
window.seleniumTestUtils.submitForm();

// Check for errors
if (window.seleniumTestUtils.hasErrors()) {
    console.log(window.seleniumTestUtils.getErrorMessages());
}

// Clear form
window.seleniumTestUtils.clearForm();
```

## LambdaTest Tunnel Integration

### Setup LambdaTest Tunnel
1. Install LambdaTest CLI:
   ```bash
   npm install -g @lambdatest/cli
   ```

2. Set up tunnel:
   ```bash
   lt tunnel --port 3000
   ```

3. Use the tunnel URL in your Selenium tests instead of localhost

### Configuration
- **Default Port**: 3000 (configurable via PORT environment variable)
- **Tunnel Compatible**: Yes, works with LambdaTest Tunnel
- **Localhost Access**: Required for tunnel functionality

## Validation Rules

- **Name**: Required, minimum 2 characters
- **Email**: Required, valid email format (regex: `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`)
- **Phone**: Required, valid phone format (digits, spaces, hyphens, parentheses, minimum 10 digits)
- **Message**: Required, minimum 10 characters

## API Endpoints

- `GET /` - Form page
- `GET /form` - Form page (alias)
- `GET /success` - Success page
- `POST /submit` - Form submission endpoint

## File Structure

```
selenium-test-website/
├── package.json          # Dependencies and scripts
├── server.js            # Express server
├── public/
│   ├── index.html       # Form page
│   ├── success.html     # Success page
│   ├── styles.css       # Styling
│   └── script.js        # Client-side validation
└── README.md            # This file
```

## Development

### Running in Development Mode
```bash
npm run dev
```

### Customizing Port
```bash
PORT=8080 npm start
```

## Troubleshooting

### Common Issues
1. **Port already in use**: Change the port using `PORT=8080 npm start`
2. **Dependencies not found**: Run `npm install` to install dependencies
3. **Tunnel connection issues**: Ensure the website is running on localhost before starting the tunnel

### Debug Mode
Enable debug logging by setting the NODE_ENV environment variable:
```bash
NODE_ENV=development npm start
```

## Running Selenium Tests

### Prerequisites for Testing
- Python 3.7 or higher
- Node.js (version 14 or higher) - for running the website
- Chrome browser (for Selenium WebDriver)

### Test Setup

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the website server** (in a separate terminal):
   ```bash
   npm start
   ```

3. **Run the test suite**:
   ```bash
   # Run all tests
   pytest tests/
   
   # Run with verbose output
   pytest tests/ -v
   
   # Run specific test file
   pytest tests/test_form_validation.py
   
   # Run specific test method
   pytest tests/test_form_validation.py::TestFormValidation::test_valid_form_submission
   ```

### Test Coverage

The test suite includes comprehensive validation scenarios:

- ✅ **Valid form submission** → Success page
- ✅ **Empty form submission** → All error messages
- ✅ **Invalid email format** → Email error
- ✅ **Invalid phone format** → Phone error
- ✅ **Short message** → Message error
- ✅ **Short name** → Name error
- ✅ **Clear button functionality** → Form reset
- ✅ **Multiple validation errors** → Multiple error messages
- ✅ **Valid phone formats** → Various phone number formats
- ✅ **Real-time validation** → Field blur validation
- ✅ **Form persistence** → Data preserved on validation errors
- ✅ **Success page elements** → Success page verification

### Test Configuration

- **Browser**: Chrome (headless mode for CI/CD)
- **Timeout**: 10 seconds for element waits
- **Base URL**: http://localhost:3000
- **Test Framework**: pytest

### Troubleshooting Tests

1. **ChromeDriver issues**: The tests use `webdriver-manager` to automatically download ChromeDriver
2. **Port conflicts**: Ensure the website is running on port 3000
3. **Headless mode**: Tests run in headless mode by default; remove `--headless` from `conftest.py` for visual debugging

### Running Tests in Different Modes

```bash
# Run with visible browser (for debugging)
# Edit tests/conftest.py and comment out: chrome_options.add_argument("--headless")

# Run specific test categories
pytest tests/ -k "valid"  # Run only tests with "valid" in the name
pytest tests/ -k "error"  # Run only error validation tests

# Run with detailed output
pytest tests/ -v -s

# Run and generate coverage report
pytest tests/ --cov=tests/
```

## License

MIT License - Feel free to use this for testing purposes.
