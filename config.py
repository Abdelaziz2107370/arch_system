#!/usr/bin/env python3
# Configuration File - Event Management System
# ملف الإعدادات - نظام إدارة الفعاليات

import os
import secrets
from datetime import timedelta
from pathlib import Path

class Config:
    """Application configuration class"""

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'arch_system.db').replace('\\','/')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False


    # Application settings
    SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))
    MAX_CONTENT_LENGTH = 128 * 1024 * 1024  # 128 
    # --- Session & cookie security ---
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_SECURE = True
    REMEMBER_COOKIE_HTTPONLY = True
    PREFERRED_URL_SCHEME = "https"

    # Require SECRET_KEY from environment in production
    REQUIRE_ENV_SECRET = os.environ.get("REQUIRE_ENV_SECRET", "0") == "1"

    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)
    
    # Directory configuration
    APP_ROOT = Path(__file__).parent.resolve()
    DATA_DIR = APP_ROOT / "data" / "events"
    USERS_DIR = APP_ROOT / "data" / "users"
    LOGS_DIR = APP_ROOT / "data" / "logs"
    UPLOAD_SUBDIR = "uploads"
    
    # Ensure directories exist
    @classmethod
    def init_directories(cls):
        """Initialize required directories"""
        for dir_path in [cls.DATA_DIR, cls.USERS_DIR, cls.LOGS_DIR]:
            dir_path.mkdir(parents=True, exist_ok=True)
    
    # File type restrictions
    IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
    DOCUMENT_EXTS = {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"}
    ALLOWED_EXTS = IMAGE_EXTS | DOCUMENT_EXTS
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB per file

# Fail fast in production if no SECRET_KEY was provided
if Config.REQUIRE_ENV_SECRET and not os.environ.get("SECRET_KEY"):
    raise RuntimeError("SECRET_KEY env var is required when REQUIRE_ENV_SECRET=1")


# User roles and permissions
USER_ROLES = {
    "admin": {
        "name": "مدير النظام",
        "permissions": ["create", "edit", "delete", "view_all", "manage_users"]
    },
    "coordinator": {
        "name": "منسق فعاليات",
        "permissions": ["create", "edit", "view_all"]
    },
    "creator": {
        "name": "منشئ فعاليات",
        "permissions": ["create", "edit_own", "view_all"]
    },
    "viewer": {
        "name": "مشاهد",
        "permissions": ["view_all"]
    }
}

# Event status options
EVENT_STATUSES = {
    "not_started": "لم تبدأ",
    "preparation": "قيد التحضير",
    "in_progress": "جاري التنفيذ",
    "completed": "مكتملة",
    "postponed": "مؤجلة",
    "cancelled": "ملغية"
}

# Event types with colors
EVENT_TYPES = {
    "conference": {"name": "مؤتمر", "color": "#e53e3e"},
    "workshop": {"name": "ورشة عمل", "color": "#d69e2e"},
    "exhibition": {"name": "معرض", "color": "#38a169"},
    "seminar": {"name": "ندوة", "color": "#667eea"},
    "training": {"name": "دورة تدريبية", "color": "#9f7aea"},
    "cultural": {"name": "فعالية ثقافية", "color": "#ed8936"},
    "graduation": {"name": "حفل تخريج", "color": "#3182ce"},
    "meeting": {"name": "اجتماع", "color": "#4a5568"},
    "other": {"name": "أخرى", "color": "#718096"}
}

# Department types
DEPT_TYPES = {
    "internal": {"name": "قسم الفعاليات (داخلي)", "color": "#48bb78"},
    "external": {"name": "قسم خارجي", "color": "#ed8936"}
}

# Default users data
DEFAULT_USERS = [
    {
        "username": "admin",
        "password": "admin123",
        "full_name": "المدير العام",
        "email": "admin@university.edu",
        "role": "admin"
    },
    {
        "username": "coordinator",
        "password": "coord123",
        "full_name": "منسق الفعاليات",
        "email": "coordinator@university.edu",
        "role": "coordinator"
    },
    {
        "username": "viewer",
        "password": "view123",
        "full_name": "مشاهد",
        "email": "viewer@university.edu",
        "role": "viewer"
    }
]

# Security settings
SECURITY_SETTINGS = {
    "MAX_LOGIN_ATTEMPTS": 5,
    "LOCKOUT_DURATION": timedelta(minutes=30),
    "MIN_PASSWORD_LENGTH": 6,
    "MIN_USERNAME_LENGTH": 3
    
}
# --- Session & cookie security ---
SESSION_COOKIE_SECURE = True           # send cookies over HTTPS only
SESSION_COOKIE_HTTPONLY = True         # JS can't read the cookie
SESSION_COOKIE_SAMESITE = "Lax"        # mitigate CSRF for cross-site nav
REMEMBER_COOKIE_SECURE = True
REMEMBER_COOKIE_HTTPONLY = True
PREFERRED_URL_SCHEME = "https"

# Optionally require SECRET_KEY via env in prod
REQUIRE_ENV_SECRET = os.environ.get("REQUIRE_ENV_SECRET", "0") == "1"
