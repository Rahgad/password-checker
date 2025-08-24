import re

def check_password_strength(password):
    """
    Check password strength based on multiple criteria
    """
    # Password length
    if len(password) < 8:
        return "Very Weak", "Password must be at least 8 characters long"
    
    # Check for uppercase letters
    if not re.search(r'[A-Z]', password):
        return "Weak", "Must contain at least one uppercase letter"
    
    # Check for lowercase letters
    if not re.search(r'[a-z]', password):
        return "Weak", "Must contain at least one lowercase letter"
    
    # Check for digits
    if not re.search(r'\d', password):
        return "Medium", "Must contain at least one digit"
    
    # Check for special characters
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return "Good", "Can be improved by adding a special character (!@#$%...)"
    
    # If all tests pass
    return "Very Strong", "Excellent password"

# Test the function
password = input("Enter password: ")
strength, message = check_password_strength(password)
print(f"Password strength: {strength}")
print(f"Evaluation: {message}")