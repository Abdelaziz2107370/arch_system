#!/usr/bin/env python3
# Utilities File - Event Management System
# ملف الوظائف المساعدة - نظام إدارة الفعاليات

import os
import re
import json
import secrets
from datetime import datetime
from pathlib import Path
from typing import Dict, Any
from flask import request, g
from config import Config

def log_action(action: str, details: str = "", user: str = None):
    """Log user actions for audit trail"""
    try:
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "user": user or (g.user["username"] if g.user else "anonymous"),
            "action": action,
            "details": details,
            "ip_address": request.remote_addr if request else "unknown"
        }
        
        log_file = Config.LOGS_DIR / f"actions_{datetime.now().strftime('%Y_%m')}.log"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
    except Exception as e:
        print(f"Logging error: {e}")

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_date(date_str: str) -> bool:
    """Validate date format YYYY-MM-DD"""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_time(time_str: str) -> bool:
    """Validate time format HH:MM"""
    try:
        datetime.strptime(time_str, '%H:%M')
        return True
    except ValueError:
        return False

def sanitize_input(input_str: str, max_length: int = 1000) -> str:
    """Sanitize user input"""
    if not input_str:
        return ""
    
    # Remove HTML tags and limit length
    sanitized = re.sub(r'<[^>]+>', '', str(input_str))
    return sanitized[:max_length].strip()

def secure_arabic_filename(filename: str) -> str:
    """Secure filename while preserving Arabic characters"""
    if not filename:
        return "file"
    
    # Check file extension
    name, ext = os.path.splitext(filename)
    if ext.lower() not in Config.ALLOWED_EXTS:
        raise ValueError("نوع الملف غير مسموح")
    
    dangerous_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|', '\0']
    for char in dangerous_chars:
        name = name.replace(char, '_')
    name = name.strip('. ')
    if not name:
        name = "file"
    return (name[:100] + ext)  # Limit filename length

def slugify(value: str) -> str:
    """Create URL-friendly slug from Arabic/English text"""
    if not value:
        return "event"
    
    value = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', value)
    value = value.strip().lower()
    value = re.sub(r'[^\u0600-\u06FFa-z0-9\-\s]', '', value)
    value = re.sub(r'\s+', '-', value)
    value = re.sub(r'-+', '-', value)
    return value[:50] or "event"  # Limit slug length

def new_event_folder(name: str) -> Path:
    """Create new event directory"""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = slugify(name)
    uniq = secrets.token_hex(4)
    folder = Config.DATA_DIR / f"{ts}_{slug}_{uniq}"
    upload_dir = folder / Config.UPLOAD_SUBDIR
    upload_dir.mkdir(parents=True, exist_ok=True)
    return folder

def list_events() -> list:
    """Get list of all event directories"""
    if not Config.DATA_DIR.exists():
        return []
    return sorted([p for p in Config.DATA_DIR.iterdir() if p.is_dir()], reverse=True)

def read_metadata(event_dir: Path) -> Dict[str, Any]:
    """Read event metadata from JSON file"""
    meta_file = event_dir / "metadata.json"
    if not meta_file.exists():
        return {}
    try:
        with open(meta_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error reading metadata from {meta_file}: {e}")
        return {}

def save_metadata(event_dir: Path, metadata: Dict[str, Any]) -> bool:
    """Save event metadata to JSON file"""
    try:
        meta_file = event_dir / "metadata.json"
        with open(meta_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving metadata: {e}")
        return False

def get_file_stats(event_dir: Path) -> Dict[str, int]:
    """Get statistics about uploaded files"""
    uploads_dir = event_dir / Config.UPLOAD_SUBDIR
    if not uploads_dir.exists():
        return {"images": 0, "documents": 0, "other": 0}
    
    images = documents = other = 0
    for file_path in uploads_dir.glob("*"):
        if file_path.is_file():
            if file_path.suffix.lower() in Config.IMAGE_EXTS:
                images += 1
            elif file_path.suffix.lower() in Config.DOCUMENT_EXTS:
                documents += 1
            else:
                other += 1
    
    return {"images": images, "documents": documents, "other": other}

def get_events_calendar_data() -> list:
    """Get events data formatted for calendar view"""
    from config import EVENT_TYPES
    events_data = []
    
    for event_dir in list_events():
        meta = read_metadata(event_dir)
        
        # Add preparation period to calendar if exists
        if meta.get('preparation_start_date') and meta.get('preparation_end_date'):
            prep_color = '#fef5e7'  # Light orange for preparation
            
            events_data.append({
                'id': f"{event_dir.name}_prep",
                'title': f"تحضير: {meta.get('name', 'فعالية بدون اسم')}",
                'start': meta.get('preparation_start_date'),
                'end': meta.get('preparation_end_date'),
                'color': prep_color,
                'textColor': '#d69e2e',
                'extendedProps': {
                    'status': 'preparation',
                    'event_id': event_dir.name,
                    'is_preparation': True
                }
            })
        
        # Add main event to calendar
        if meta.get('event_start_date'):
            event_type = meta.get('event_type', 'other')
            primary_color = EVENT_TYPES.get(event_type, EVENT_TYPES['other'])['color']
            
            end_date = meta.get('event_end_date', meta.get('event_start_date'))
            
            events_data.append({
                'id': event_dir.name,
                'title': meta.get('name', 'فعالية بدون اسم'),
                'start': meta.get('event_start_date'),
                'end': end_date,
                'color': primary_color,
                'textColor': '#ffffff',
                'extendedProps': {
                    'status': meta.get('status', 'not_started'),
                    'location': meta.get('location', ''),
                    'event_type': event_type,
                    'dept_type': meta.get('dept_type', 'internal'),
                    'start_time': meta.get('start_time', ''),
                    'end_time': meta.get('end_time', ''),
                    'is_preparation': False
                }
            })
    return events_data

def format_datetime(dt_str: str) -> str:
    """Format datetime string for display"""
    if not dt_str:
        return 'غير محدد'
    try:
        dt = datetime.fromisoformat(dt_str.replace('Z', '+00:00'))
        return dt.strftime('%Y-%m-%d %H:%M')
    except:
        return dt_str

def calculate_task_progress(tasks: list) -> tuple:
    """Calculate task completion progress"""
    if not tasks:
        return 0, 0, 0.0
    
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    return total_tasks, completed_tasks, progress