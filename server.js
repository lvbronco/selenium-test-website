const express = require('express');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(express.static('public'));

// Routes
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.get('/form', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.get('/success', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'success.html'));
});

// Form submission endpoint
app.post('/submit', (req, res) => {
    const { name, email, phone, message } = req.body;
    
    // Server-side validation
    const errors = {};
    
    if (!name || name.trim().length < 2) {
        errors.name = 'Name is required and must be at least 2 characters';
    }
    
    if (!email || !isValidEmail(email)) {
        errors.email = 'Valid email is required';
    }
    
    if (!phone || !isValidPhone(phone)) {
        errors.phone = 'Valid phone number is required';
    }
    
    if (!message || message.trim().length < 10) {
        errors.message = 'Message is required and must be at least 10 characters';
    }
    
    // If there are validation errors, return them
    if (Object.keys(errors).length > 0) {
        return res.status(400).json({ errors });
    }
    
    // If validation passes, redirect to success page
    res.redirect('/success');
});

// Helper functions
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function isValidPhone(phone) {
    // Basic phone validation - digits, spaces, hyphens, parentheses
    const phoneRegex = /^[\d\s\-\(\)]+$/;
    const digitsOnly = phone.replace(/\D/g, '');
    return phoneRegex.test(phone) && digitsOnly.length >= 10;
}

// Start server
app.listen(PORT, () => {
    console.log(`Selenium Test Website running on http://localhost:${PORT}`);
    console.log('Ready for LambdaTest Tunnel testing!');
});
