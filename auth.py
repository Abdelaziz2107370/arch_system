#!/usr/bin/env python3
# Authentication & Security File - Event Management System
# ملف المصادقة والأمان - نظام إدارة الفعاليات

import json
from datetime import datetime, timedelta
from typing import Optional, Dict
from functools import wraps
from flask import session, g, redirect, url_for, flash, request
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config, USER_ROLES, SECURITY_SETTINGS
from utils import log_action, validate_email, sanitize_input
import secrets
from flask import request, session, abort


def create_user(username: str, password: str, full_name: str, email: str, role: str = "viewer") -> bool:
    """Create a new user with validation"""
    # Input validation
    if not all([username, password, full_name, email]) or role not in USER_ROLES:
        return False
    
    if len(username) < SECURITY_SETTINGS["MIN_USERNAME_LENGTH"]:
        return False
        
    if len(password) < SECURITY_SETTINGS["MIN_PASSWORD_LENGTH"]:
        return False
        
    if not validate_email(email):
        return False
    
    username = sanitize_input(username, 50)
    full_name = sanitize_input(full_name, 100)
    email = sanitize_input(email, 100)
    
    user_file = Config.USERS_DIR / f"{username}.json"
    if user_file.exists():
        return False
    
    user_data = {
        "username": username,
        "password_hash": generate_password_hash(password, method='pbkdf2:sha256'),
        "full_name": full_name,
        "email": email,
        "role": role,
        "created_at": datetime.now().isoformat(),
        "last_login": None,
        "active": True,
        "failed_login_attempts": 0,
        "locked_until": None
    }
    
    try:
        Config.USERS_DIR.mkdir(parents=True, exist_ok=True)
        user_file.write_text(json.dumps(user_data, ensure_ascii=False, indent=2), encoding="utf-8")
        log_action("USER_CREATED", f"User {username} created with role {role}")
        return True
    except Exception as e:
        print(f"Error creating user: {e}")
        return False

def get_user(username: str) -> Optional[Dict]:
    """Get user data by username"""
    username = sanitize_input(username, 50)
    user_file = Config.USERS_DIR / f"{username}.json"
    if not user_file.exists():
        return None
    
    try:
        return json.loads(user_file.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"Error reading user data: {e}")
        return None

def authenticate_user(username: str, password: str) -> bool:
    """Authenticate user credentials with rate limiting"""
    user = get_user(username)
    if not user or not user.get("active", False):
        return False
    
    # Check if account is locked
    if user.get("locked_until"):
        try:
            lock_time = datetime.fromisoformat(user["locked_until"])
            if datetime.now() < lock_time:
                return False
        except:
            pass  # Invalid lock time format, continue
    
    # Check password
    if not check_password_hash(user["password_hash"], password):
        # Increment failed attempts
        user["failed_login_attempts"] = user.get("failed_login_attempts", 0) + 1
        
        # Lock account after max attempts
        if user["failed_login_attempts"] >= SECURITY_SETTINGS["MAX_LOGIN_ATTEMPTS"]:
            user["locked_until"] = (datetime.now() + SECURITY_SETTINGS["LOCKOUT_DURATION"]).isoformat()
            log_action("ACCOUNT_LOCKED", f"Account {username} locked due to failed attempts")
        
        # Save updated user data
        _save_user_data(username, user)
        return False
    
    # Reset failed attempts on successful login
    if user.get("failed_login_attempts", 0) > 0:
        user["failed_login_attempts"] = 0
        user["locked_until"] = None
        _save_user_data(username, user)
    
    return True

def _save_user_data(username: str, user_data: dict):
    """Private helper to save user data"""
    try:
        user_file = Config.USERS_DIR / f"{username}.json"
        user_file.write_text(json.dumps(user_data, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception as e:
        print(f"Error saving user data: {e}")

def update_last_login(username: str):
    """Update user's last login timestamp"""
    user_file = Config.USERS_DIR / f"{username}.json"
    if user_file.exists():
        try:
            user_data = json.loads(user_file.read_text(encoding="utf-8"))
            user_data["last_login"] = datetime.now().isoformat()
            user_file.write_text(json.dumps(user_data, ensure_ascii=False, indent=2), encoding="utf-8")
            log_action("USER_LOGIN", f"User {username} logged in")
        except Exception as e:
            print(f"Error updating last login: {e}")

def get_all_users() -> list:
    """Get all users (excluding sensitive data)"""
    users = []
    if not Config.USERS_DIR.exists():
        return users
        
    for user_file in Config.USERS_DIR.glob("*.json"):
        try:
            user_data = json.loads(user_file.read_text(encoding="utf-8"))
            # Remove sensitive data
            user_data.pop("password_hash", None)
            users.append(user_data)
        except Exception as e:
            print(f"Error reading user file {user_file}: {e}")
            continue
    return sorted(users, key=lambda x: x.get("created_at", ""))

def has_permission(permission: str) -> bool:
    """Check if current user has permission"""
    if not g.user:
        return False
    
    user_permissions = USER_ROLES.get(g.user["role"], {}).get("permissions", [])
    return permission in user_permissions

def can_edit_event(event_meta: Dict) -> bool:
    """Check if current user can edit this event"""
    if not g.user:
        return False
    
    if has_permission("edit"):
        return True
    
    if has_permission("edit_own"):
        return event_meta.get("created_by") == g.user["username"]
    
    return False

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            log_action("UNAUTHORIZED_ACCESS", f"Attempted access to {request.endpoint}")
            flash("يجب تسجيل الدخول أولاً", "error")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def permission_required(permission: str):
    """Decorator to require specific permission"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not has_permission(permission):
                log_action("PERMISSION_DENIED", f"User attempted {permission} on {request.endpoint}")
                flash("ليس لديك صلاحية للقيام بهذا الإجراء", "error")
                return redirect(url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def load_logged_in_user():
    """Load current user data before each request"""
    user_id = session.get('user_id')
    if user_id is None:
        g.user = None
    else:
        g.user = get_user(user_id)
        if not g.user:
            session.clear()
            g.user = None

def add_security_headers(response):
    """Add security headers to response"""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response



def generate_csrf_token() -> str:
    token = session.get("_csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf"] = token
    return token

def csrf_protect():
    """
    Global CSRF guard for all unsafe methods.
    Accept token from:
      - form field: csrf_token
      - JSON body: csrf_token
      - header:    X-CSRF-Token
    """
    if request.method in ("POST", "PUT", "PATCH", "DELETE"):
        token = (
            request.form.get("csrf_token")
            or (request.get_json(silent=True) or {}).get("csrf_token")
            or request.headers.get("X-CSRF-Token")
        )
        if not token or token != session.get("_csrf"):
            abort(400, description="Invalid CSRF token")