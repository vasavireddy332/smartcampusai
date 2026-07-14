import re
from datetime import datetime
from typing import Tuple, Dict, Any, Optional
from utils.database import load_users, save_users, hash_password, verify_password

def validate_email_format(email: str) -> bool:
    """Validates if email format is standard."""
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(email_regex, email))

def validate_password_strength(password: str) -> Tuple[bool, str]:
    """Validates the strength of a password."""
    if len(password) < 6:
        return False, "Password must be at least 6 characters long."
    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one digit."
    if not any(char.isalpha() for char in password):
        return False, "Password must contain at least one letter."
    return True, "Strong password."

def register_user(full_name: str, email: str, password: str, role: str) -> Tuple[bool, str]:
    """Registers a new user and hashes their password."""
    # Input cleanings
    full_name = full_name.strip()
    email = email.strip().lower()
    
    if not full_name or not email or not password or not role:
        return False, "All fields are required."
        
    if not validate_email_format(email):
        return False, "Invalid email format."
        
    is_strong, strength_msg = validate_password_strength(password)
    if not is_strong:
        return False, strength_msg
        
    users = load_users()
    
    # Check duplicate email
    for user in users:
        if user['email'] == email:
            return False, "A user with this email already exists."
            
    # Generate new user ID
    user_id = f"U-{1000 + len(users) + 1}"
    
    new_user = {
        "user_id": user_id,
        "full_name": full_name,
        "email": email,
        "password": hash_password(password),
        "role": role,
        "created_at": datetime.now().isoformat(),
        "profile_image": None
    }
    
    users.append(new_user)
    if save_users(users):
        return True, "Registration successful! You can now log in."
    else:
        return False, "Database save error. Please try again."

def login_user(email: str, password: str) -> Tuple[bool, Optional[Dict[str, Any]]]:
    """Authenticates a user and returns their user profile if successful."""
    email = email.strip().lower()
    users = load_users()
    
    for user in users:
        if user['email'] == email:
            if verify_password(password, user['password']):
                # Return profile without sensitive password field
                profile = user.copy()
                profile.pop('password', None)
                return True, profile
            break
            
    return False, None
