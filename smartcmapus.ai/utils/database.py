import json
import os
from typing import List, Dict, Any
from datetime import datetime
import hashlib
from config.config import Config

# Try to import bcrypt
HAS_BCRYPT = False
try:
    import bcrypt
    HAS_BCRYPT = True
except ImportError:
    pass

def hash_password(password: str) -> str:
    """Hashes a password using bcrypt if available, otherwise falls back to SHA-256."""
    if HAS_BCRYPT:
        try:
            return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        except Exception:
            pass
    return "sha256$" + hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    """Verifies a password against its hash (supporting both bcrypt and SHA-256)."""
    if hashed.startswith("sha256$"):
        calc = "sha256$" + hashlib.sha256(password.encode('utf-8')).hexdigest()
        return calc == hashed
        
    if HAS_BCRYPT:
        try:
            return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
        except Exception:
            return False
    return False

def init_default_users() -> List[Dict[str, Any]]:
    """Generates default hashed users for testing the application."""
    default_users = [
        {
            "user_id": "U-1001",
            "full_name": "Demo Admin",
            "email": "admin@smartcampus.edu",
            "password": hash_password("admin123"),
            "role": "Admin",
            "created_at": datetime.now().isoformat(),
            "profile_image": None
        },
        {
            "user_id": "U-1002",
            "full_name": "Demo Student",
            "email": "student@smartcampus.edu",
            "password": hash_password("student123"),
            "role": "Student",
            "created_at": datetime.now().isoformat(),
            "profile_image": None
        },
        {
            "user_id": "U-1003",
            "full_name": "Demo Faculty",
            "email": "faculty@smartcampus.edu",
            "password": hash_password("faculty123"),
            "role": "Faculty",
            "created_at": datetime.now().isoformat(),
            "profile_image": None
        }
    ]
    return default_users

def load_users() -> List[Dict[str, Any]]:
    """Loads users from the JSON file database."""
    db_path = Config.USERS_DB_PATH
    if not db_path.exists() or db_path.stat().st_size == 0:
        default_users = init_default_users()
        save_users(default_users)
        return default_users
    
    try:
        with open(db_path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                default_users = init_default_users()
                save_users(default_users)
                return default_users
            return json.loads(content)
    except (json.JSONDecodeError, IOError) as e:
        # Fallback and log
        print(f"Error loading users: {e}. Re-initializing with default users.")
        default_users = init_default_users()
        save_users(default_users)
        return default_users

def save_users(users: List[Dict[str, Any]]) -> bool:
    """Saves users to the JSON file database."""
    db_path = Config.USERS_DB_PATH
    try:
        db_path.parent.mkdir(parents=True, exist_ok=True)
        with open(db_path, 'w', encoding='utf-8') as f:
            json.dump(users, f, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"Error saving users: {e}")
        return False

def load_campus_data() -> Dict[str, Any]:
    """Loads campus data from data/campus_data.json."""
    db_path = Config.CAMPUS_DB_PATH
    if not db_path.exists():
        # Return a minimum skeleton if missing
        return {
            "campus_stats": {"total_students": 0, "total_faculty": 0, "average_attendance": 0, "active_courses": 0},
            "departments": [],
            "courses": [],
            "faculty": [],
            "timetable": [],
            "notices": [],
            "events": [],
            "attendance_trends": {"months": [], "CSE": [], "ECE": [], "ME": [], "IT": []},
            "attendance_logs": []
        }
    try:
        with open(db_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error loading campus data: {e}")
        return {}

def save_campus_data(data: Dict[str, Any]) -> bool:
    """Saves campus data to data/campus_data.json."""
    db_path = Config.CAMPUS_DB_PATH
    try:
        db_path.parent.mkdir(parents=True, exist_ok=True)
        with open(db_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"Error saving campus data: {e}")
        return False
