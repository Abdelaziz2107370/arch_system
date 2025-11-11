#!/usr/bin/env python3
# Models/Data Layer - Event Management System
# طبقة النماذج والبيانات - نظام إدارة الفعاليات

import os
import json
import secrets
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
from werkzeug.utils import secure_filename
from flask import g
from config import Config, DEFAULT_USERS, EVENT_TYPES
from utils import (
    sanitize_input, secure_arabic_filename, new_event_folder, 
    list_events, read_metadata, save_metadata, get_file_stats,
    log_action, validate_date, validate_time, calculate_task_progress
)
from auth import create_user, get_user

def init_default_users():
    """Create default users if none exist"""
    if not list(Config.USERS_DIR.glob("*.json")):
        Config.USERS_DIR.mkdir(parents=True, exist_ok=True)
        for user_data in DEFAULT_USERS:
            create_user(
                username=user_data["username"],
                password=user_data["password"],
                full_name=user_data["full_name"],
                email=user_data["email"],
                role=user_data["role"]
            )
        print("تم إنشاء المستخدمين الافتراضيين بنجاح")

class EventModel:
    """Event data model and operations"""
    
    @staticmethod
    def create_event(form_data, files) -> tuple:
        """Create a new event with validation"""
        try:
            name = sanitize_input(form_data.get("name", "").strip(), 200)
            if not name:
                return False, "اسم الفعالية مطلوب"
            
            # Validate dates
            prep_start = form_data.get("preparation_start_date", "").strip()
            prep_end = form_data.get("preparation_end_date", "").strip()
            event_start = form_data.get("event_start_date", "").strip()
            event_end = form_data.get("event_end_date", "").strip()
            
            # Date validation
            dates_to_validate = [prep_start, prep_end, event_start, event_end]
            for date_str in dates_to_validate:
                if date_str and not validate_date(date_str):
                    return False, "تنسيق التاريخ غير صحيح"
            
            # Time validation
            start_time = form_data.get("start_time", "").strip()
            end_time = form_data.get("end_time", "").strip()
            
            times_to_validate = [start_time, end_time]
            for time_str in times_to_validate:
                if time_str and not validate_time(time_str):
                    return False, "تنسيق الوقت غير صحيح"
            
            # Create event directory
            event_dir = new_event_folder(name)
            uploads_dir = event_dir / Config.UPLOAD_SUBDIR
            
            # Handle file uploads
            saved_files = EventModel._process_file_uploads(files, uploads_dir)
            
            # Parse tasks
            tasks = EventModel._parse_tasks(form_data)
            
            # Parse external links
            external_links = EventModel._parse_external_links(form_data.get("external_links", ""))
            
            # Create metadata
            metadata = {
                "name": name,
                "preparation_start_date": prep_start,
                "preparation_end_date": prep_end,
                "event_start_date": event_start,
                "event_end_date": event_end,
                "start_time": start_time,
                "end_time": end_time,
                "location": sanitize_input(form_data.get("location", "").strip(), 200),
                "description": sanitize_input(form_data.get("description", "").strip(), 1000),
                "organizing_body": sanitize_input(form_data.get("organizing_body", "").strip(), 200),
                "supervisor": sanitize_input(form_data.get("supervisor", "").strip(), 100),
                "tasks": tasks,
                "status": form_data.get("status", "not_started"),
                "notes": sanitize_input(form_data.get("notes", "").strip(), 2000),
                "external_links": external_links,
                "created_at": datetime.now().isoformat(timespec="seconds"),
                "updated_at": datetime.now().isoformat(timespec="seconds"),
                "created_by": g.user["username"],
                "created_by_name": g.user["full_name"],
                "updated_by": g.user["username"],
                "updated_by_name": g.user["full_name"],
                "files": saved_files,
                "priority": form_data.get("priority", "medium"),
                "budget": sanitize_input(form_data.get("budget", "").strip(), 100),
                "expected_attendees": sanitize_input(form_data.get("expected_attendees", "").strip(), 20),
                "event_type": form_data.get("event_type", "other"),
                "dept_type": form_data.get("dept_type", "internal"),
            }
            
            # Save metadata
            if save_metadata(event_dir, metadata):
                log_action("EVENT_CREATED", f"Event '{name}' created", g.user["username"])
                return True, event_dir.name
            else:
                return False, "حدث خطأ أثناء حفظ الفعالية"
                
        except Exception as e:
            log_action("EVENT_CREATE_ERROR", f"Error creating event: {str(e)}", g.user["username"])
            print(f"Error creating event: {e}")
            return False, "حدث خطأ أثناء إنشاء الفعالية"
    
    @staticmethod
    def _process_file_uploads(files, uploads_dir) -> List[Dict]:
        """Process uploaded files with security checks"""
        saved_files = []
        
        for f in files:
            if not f or not f.filename:
                continue
            
            try:
                # Check file size
                f.seek(0, os.SEEK_END)
                file_size = f.tell()
                f.seek(0)
                
                if file_size > Config.MAX_FILE_SIZE:
                    print(f"File {f.filename} too large, skipping")
                    continue
                
                safe_filename = secure_arabic_filename(f.filename)
                target = uploads_dir / safe_filename
                
                # Handle duplicate filenames
                base, ext = os.path.splitext(safe_filename)
                counter = 1
                while target.exists():
                    target = uploads_dir / f"{base}_({counter}){ext}"
                    counter += 1
                
                f.save(target)
                
                file_ext = ext.lower()
                if file_ext in Config.IMAGE_EXTS:
                    file_type = "images"
                elif file_ext in Config.DOCUMENT_EXTS:
                    file_type = "documents"
                else:
                    file_type = "other"
                    
                saved_files.append({
                    "filename": target.name,
                    "original_name": f.filename,
                    "display_name": f.filename,
                    "size": target.stat().st_size if target.exists() else 0,
                    "type": file_type
                })
            except ValueError as e:
                print(f"File validation error: {e}")
                continue
            except Exception as e:
                print(f"Error saving file {f.filename}: {e}")
                continue
        
        return saved_files
    
    @staticmethod
    def _parse_tasks(form_data) -> List[Dict]:
        """Parse tasks from form data"""
        tasks = []
        task_names = form_data.getlist("task_name")
        task_assignees = form_data.getlist("task_assignee")
        
        for i, task_name in enumerate(task_names):
            task_name = sanitize_input(task_name, 200)
            if task_name and task_name.strip():
                assignee = task_assignees[i] if i < len(task_assignees) else ""
                assignee = sanitize_input(assignee, 100)
                tasks.append({
                    "name": task_name.strip(),
                    "assignee": assignee.strip(),
                    "completed": False
                })
        
        return tasks
    
    @staticmethod
    def _parse_external_links(links_text: str) -> List[str]:
        """Parse and validate external links"""
        external_links_text = sanitize_input(links_text.strip(), 2000)
        external_links = []
        if external_links_text:
            for link in external_links_text.split("\n"):
                link = link.strip()
                if link and (link.startswith("http://") or link.startswith("https://")):
                    external_links.append(link)
        return external_links
    
    @staticmethod
    def get_event_detail(event_id: str) -> Optional[Dict]:
        """Get detailed event information"""
        event_id = sanitize_input(event_id, 100)
        event_dir = Config.DATA_DIR / event_id
        if not event_dir.exists():
            return None
        
        meta = read_metadata(event_dir)
        uploads_dir = event_dir / Config.UPLOAD_SUBDIR
        
        # Add user names
        if meta.get("created_by"):
            creator = get_user(meta["created_by"])
            meta["created_by_name"] = creator["full_name"] if creator else meta["created_by"]
        
        if meta.get("updated_by"):
            updater = get_user(meta["updated_by"])
            meta["updated_by_name"] = updater["full_name"] if updater else meta["updated_by"]
        
        # Categorize files
        files_by_type = {"images": [], "documents": [], "other": []}
        if uploads_dir.exists():
            for file_info in meta.get("files", []):
                file_path = uploads_dir / file_info["filename"]
                if file_path.exists():
                    file_type = file_info.get("type", "other")
                    if file_type in files_by_type:
                        files_by_type[file_type].append(file_info)
                    else:
                        files_by_type["other"].append(file_info)
        
        # Calculate progress
        total_tasks, completed_tasks, progress = calculate_task_progress(meta.get("tasks", []))
        
        log_action("EVENT_VIEWED", f"Viewed event '{meta.get('name', event_id)}'")
        
        return {
            "event_id": event_id,
            "meta": meta,
            "files_by_type": files_by_type,
            "progress": progress,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks
        }
    
    @staticmethod
    def update_event(event_id: str, form_data) -> tuple:
        """Update existing event"""
        event_id = sanitize_input(event_id, 100)
        event_dir = Config.DATA_DIR / event_id
        if not event_dir.exists():
            return False, "الفعالية غير موجودة"
        
        meta = read_metadata(event_dir)
        
        try:
            # Validate dates and times
            prep_start = form_data.get("preparation_start_date", "").strip()
            prep_end = form_data.get("preparation_end_date", "").strip()
            event_start = form_data.get("event_start_date", "").strip()
            event_end = form_data.get("event_end_date", "").strip()
            start_time = form_data.get("start_time", "").strip()
            end_time = form_data.get("end_time", "").strip()
            
            # Validate dates
            dates_to_validate = [prep_start, prep_end, event_start, event_end]
            for date_str in dates_to_validate:
                if date_str and not validate_date(date_str):
                    return False, "تنسيق التاريخ غير صحيح"
            
            # Validate times
            times_to_validate = [start_time, end_time]
            for time_str in times_to_validate:
                if time_str and not validate_time(time_str):
                    return False, "تنسيق الوقت غير صحيح"
            
            # Parse external links
            external_links = EventModel._parse_external_links(form_data.get("external_links", ""))
            
            # Update metadata
            meta.update({
                "name": sanitize_input(form_data.get("name", "").strip(), 200),
                "preparation_start_date": prep_start,
                "preparation_end_date": prep_end,
                "event_start_date": event_start,
                "event_end_date": event_end,
                "start_time": start_time,
                "end_time": end_time,
                "location": sanitize_input(form_data.get("location", "").strip(), 200),
                "description": sanitize_input(form_data.get("description", "").strip(), 1000),
                "organizing_body": sanitize_input(form_data.get("organizing_body", "").strip(), 200),
                "supervisor": sanitize_input(form_data.get("supervisor", "").strip(), 100),
                "status": form_data.get("status", "not_started"),
                "notes": sanitize_input(form_data.get("notes", "").strip(), 2000),
                "external_links": external_links,
                "updated_at": datetime.now().isoformat(timespec="seconds"),
                "updated_by": g.user["username"],
                "updated_by_name": g.user["full_name"],
                "priority": form_data.get("priority", "medium"),
                "budget": sanitize_input(form_data.get("budget", "").strip(), 100),
                "expected_attendees": sanitize_input(form_data.get("expected_attendees", "").strip(), 20),
                "event_type": form_data.get("event_type", "other"),
                "dept_type": form_data.get("dept_type", "internal"),
            })
            
            # Update tasks
            tasks = []
            task_names = form_data.getlist("task_name")
            task_assignees = form_data.getlist("task_assignee")
            task_completed = form_data.getlist("task_completed")
            
            for i, task_name in enumerate(task_names):
                task_name = sanitize_input(task_name, 200)
                if task_name and task_name.strip():
                    assignee = task_assignees[i] if i < len(task_assignees) else ""
                    assignee = sanitize_input(assignee, 100)
                    completed = f"task_{i}" in task_completed
                    tasks.append({
                        "name": task_name.strip(),
                        "assignee": assignee.strip(),
                        "completed": completed
                    })
            
            meta["tasks"] = tasks
            
            if save_metadata(event_dir, meta):
                log_action("EVENT_UPDATED", f"Event '{meta['name']}' updated")
                return True, "تم تحديث الفعالية بنجاح"
            else:
                return False, "حدث خطأ أثناء حفظ التحديثات"
            
        except Exception as e:
            log_action("EVENT_UPDATE_ERROR", f"Error updating event {event_id}: {str(e)}")
            print(f"Error updating event: {e}")
            return False, "حدث خطأ أثناء تحديث الفعالية"
    
    @staticmethod
    def update_task_status(event_id: str, task_index: int, completed: bool) -> tuple:
        """Update task completion status"""
        try:
            event_id = sanitize_input(event_id, 100)
            event_dir = Config.DATA_DIR / event_id
            if not event_dir.exists():
                return False, "الفعالية غير موجودة", {}
            
            meta = read_metadata(event_dir)
            tasks = meta.get("tasks", [])
            
            if 0 <= task_index < len(tasks):
                tasks[task_index]["completed"] = bool(completed)
                meta["updated_at"] = datetime.now().isoformat(timespec="seconds")
                meta["updated_by"] = g.user["username"]
                meta["updated_by_name"] = g.user["full_name"]
                
                if save_metadata(event_dir, meta):
                    total_tasks, completed_tasks, progress = calculate_task_progress(tasks)
                    
                    log_action("TASK_UPDATED", f"Task {task_index} in event '{meta['name']}' marked as {'completed' if completed else 'pending'}")
                    
                    return True, "تم تحديث المهمة", {
                        "completed_tasks": completed_tasks,
                        "total_tasks": total_tasks,
                        "progress": progress
                    }
                else:
                    return False, "فشل في حفظ التغييرات", {}
            
            return False, "رقم المهمة غير صحيح", {}
            
        except Exception as e:
            log_action("TASK_UPDATE_ERROR", f"Error updating task: {str(e)}")
            print(f"Error updating task status: {e}")
            return False, "خطأ في الخادم", {}
    
    @staticmethod
    def get_all_events_data():
        """Get all events with metadata for dashboard"""
        events_data = []
        for event_dir in list_events():
            meta = read_metadata(event_dir)
            file_stats = get_file_stats(event_dir)
            
            # Add user names
            if meta.get("created_by"):
                creator = get_user(meta["created_by"])
                meta["created_by_name"] = creator["full_name"] if creator else meta["created_by"]
            
            if meta.get("updated_by"):
                updater = get_user(meta["updated_by"])
                meta["updated_by_name"] = updater["full_name"] if updater else meta["updated_by"]
            
            events_data.append({
                "id": event_dir.name,
                "meta": meta,
                "file_stats": file_stats
            })
        
        return events_data
    
    @staticmethod
    def delete_event(event_id: str) -> tuple:
        """Delete an event"""
        event_id = sanitize_input(event_id, 100)
        event_dir = Config.DATA_DIR / event_id
        if not event_dir.exists():
            return False, "الفعالية غير موجودة"
        
        try:
            meta = read_metadata(event_dir)
            event_name = meta.get("name", event_id)
            
            import shutil
            shutil.rmtree(event_dir)
            
            log_action("EVENT_DELETED", f"Event '{event_name}' deleted")
            return True, "تم حذف الفعالية بنجاح"
        except Exception as e:
            log_action("EVENT_DELETE_ERROR", f"Error deleting event {event_id}: {str(e)}")
            print(f"Error deleting event: {e}")
            return False, "حدث خطأ أثناء حذف الفعالية"