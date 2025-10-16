<!-- d07e83bf-a071-40e5-9859-031155c4d084 8cf0588c-9c9d-4f53-9c70-f1ac15676281 -->
# Create Java Maven TestNG Selenium Project

## Overview

Create a parallel Java Maven TestNG project at `/Users/matthewedwards/selenium-test-website-java/` that replicates the existing Python Selenium tests. The Node.js Express server will remain unchanged to serve the HTML pages.

## Project Structure

```
selenium-test-website-java/
├── pom.xml                          # Maven configuration
├── README.md                        # Java-specific documentation
├── src/
│   ├── main/java/
│   │   └── com/selenium/utils/
│   │       └── FormHelper.java      # Helper class for form interactions
│   └── test/java/
│       └── com/selenium/tests/
│           ├── BaseTest.java        # Base test class with setup/teardown
│           └── FormValidationTest.java  # All test cases
└── testng.xml                       # TestNG suite configuration
```

## Key Components

### 1. Maven Configuration (`pom.xml`)

- Java 11+
- Selenium WebDriver 4.15.2
- TestNG (latest version)
- WebDriverManager for automatic driver management
- Maven Surefire plugin for test execution

### 2. Base Test Class (`BaseTest.java`)

Convert Python `conftest.py` fixtures to Java:

- `@BeforeMethod` setup: Initialize ChromeDriver with headless options
- `@AfterMethod` teardown: Quit driver
- WebDriverWait with 10-second timeout
- Base URL configuration (http://localhost:3000)

### 3. Form Helper Class (`FormHelper.java`)

Convert Python `FormHelper` class methods:

- `fillName()`, `fillEmail()`, `fillPhone()`, `fillMessage()`
- `fillForm()` - fill all fields at once
- `submitForm()` - JavaScript form submission
- `clearForm()` - reset form
- `getErrorMessage()`, `hasError()`, `getAllErrors()`
- `isOnSuccessPage()`, `getFormData()`

### 4. Test Class (`FormValidationTest.java`)

Convert all 13 Python test methods to TestNG:

- `testValidFormSubmission()` - valid submission → success page
- `testEmptyFormSubmission()` - empty form → all errors
- `testInvalidEmail()` - invalid email format
- `testInvalidPhone()` - invalid phone format
- `testShortMessage()` - message < 10 chars
- `testShortName()` - name < 2 chars
- `testClearButton()` - clear functionality
- `testMultipleValidationErrors()` - multiple invalid fields
- `testValidPhoneFormats()` - various phone formats
- `testRealTimeValidation()` - blur validation
- `testFormPersistenceOnValidationError()` - data persistence
- `testSuccessPageElements()` - success page verification

### 5. TestNG Configuration (`testng.xml`)

- Suite configuration for parallel execution
- Test grouping (smoke, regression, validation)
- Reporting configuration

### 6. Documentation (`README.md`)

- Java/Maven setup instructions
- Running tests with Maven (`mvn test`)
- Running specific tests
- TestNG report location
- Prerequisites (Java 11+, Maven, Node.js server running)

## Element Locators (same as Python)

- Name: `#name-input`
- Email: `#email-input`
- Phone: `#phone-input`
- Message: `#message-input`
- Submit: `#submit-btn`
- Clear: `#clear-btn`
- Errors: `#name-error`, `#email-error`, `#phone-error`, `#message-error`

## Testing Approach

- Use TestNG annotations (`@Test`, `@BeforeMethod`, `@AfterMethod`)
- Assertions with TestNG Assert class
- Same validation logic as Python tests
- Headless Chrome for CI/CD compatibility
- WebDriverManager for automatic ChromeDriver setup

### To-dos

- [ ] Create Java Maven project directory structure and base folders
- [ ] Create pom.xml with Selenium, TestNG, and WebDriverManager dependencies
- [ ] Create BaseTest.java with WebDriver setup and teardown methods
- [ ] Create FormHelper.java utility class for form interactions
- [ ] Create FormValidationTest.java with all 13 test methods converted from Python
- [ ] Create testng.xml suite configuration file
- [ ] Create README.md with Java-specific setup and execution instructions
- [ ] Create .gitignore for Java/Maven project