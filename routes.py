#!/usr/bin/env python3
# Routes File - Event Management System
# ملف المسارات - نظام إدارة الفعاليات

from flask import (
    request, redirect, url_for, render_template_string, send_from_directory,
    abort, flash, jsonify, session, g
)
from werkzeug.utils import secure_filename
from config import Config, EVENT_STATUSES, EVENT_TYPES, DEPT_TYPES, USER_ROLES
from auth import (
    authenticate_user, update_last_login, get_all_users, create_user,
    login_required, permission_required, load_logged_in_user, 
    add_security_headers, has_permission, can_edit_event
)
from models import EventModel
from utils import log_action, sanitize_input, validate_email, get_events_calendar_data

# Import templates (we'll create these in the next step)
from templates import (
    LOGIN_TEMPLATE, INDEX_TEMPLATE, CALENDAR_TEMPLATE, 
    DETAIL_TEMPLATE, EDIT_TEMPLATE, USER_MANAGEMENT_TEMPLATE
)

def register_routes(app):
    """Register all application routes"""
    
    # Register before_request handlers
    app.before_request(load_logged_in_user)
    app.after_request(add_security_headers)
    
    @app.route("/login", methods=["GET", "POST"])
    def login():
        """User login"""
        if request.method == "POST":
            username = sanitize_input(request.form.get("username", "").strip(), 50)
            password = request.form.get("password", "")
            
            if not username or not password:
                flash("جميع الحقول مطلوبة", "error")
                return render_template_string(LOGIN_TEMPLATE)
            
            if authenticate_user(username, password):
                session["user_id"] = username
                session.permanent = True
                update_last_login(username)
                flash("تم تسجيل الدخول بنجاح!", "success")
                return redirect(url_for("index"))
            else:
                log_action("LOGIN_FAILED", f"Failed login attempt for {username}")
                flash("اسم المستخدم أو كلمة المرور غير صحيحة", "error")
        
        return render_template_string(LOGIN_TEMPLATE)
    
    @app.route("/logout")
    @login_required
    def logout():
        """User logout"""
        log_action("USER_LOGOUT", f"User {g.user['username']} logged out")
        session.clear()
        flash("تم تسجيل الخروج بنجاح", "success")
        return redirect(url_for("login"))
    
    @app.route("/")
    @login_required
    def index():
        """Main dashboard"""
        view_mode = request.args.get('view', 'list')
        
        # Get all events data
        events_data = EventModel.get_all_events_data()
        
        # Calculate statistics
        total_events = len(events_data)
        status_counts = {}
        type_counts = {}
        dept_counts = {}
        
        for event in events_data:
            status = event["meta"].get("status", "not_started")
            status_counts[status] = status_counts.get(status, 0) + 1
            
            event_type = event["meta"].get("event_type", "other")
            type_counts[event_type] = type_counts.get(event_type, 0) + 1
            
            dept_type = event["meta"].get("dept_type", "internal")
            dept_counts[dept_type] = dept_counts.get(dept_type, 0) + 1
        
        template_data = {
            'events': events_data,
            'total_events': total_events,
            'status_counts': status_counts,
            'type_counts': type_counts,
            'dept_counts': dept_counts,
            'event_statuses': EVENT_STATUSES,
            'event_types': EVENT_TYPES,
            'dept_types': DEPT_TYPES,
            'user_roles': USER_ROLES,
            'has_permission': has_permission
        }
        
        if view_mode == 'calendar':
            template_data['calendar_events'] = get_events_calendar_data()
            return render_template_string(CALENDAR_TEMPLATE, **template_data)
        else:
            return render_template_string(INDEX_TEMPLATE, **template_data)
    
    @app.route("/create", methods=["POST"])
    @login_required
    @permission_required("create")
    def create_event():
        """Create new event"""
        files = request.files.getlist("files")
        success, result = EventModel.create_event(request.form, files)
        
        if success:
            flash("تم إنشاء الفعالية بنجاح!", "success")
            return redirect(url_for("event_detail", event_id=result))
        else:
            flash(result, "error")
            return redirect(url_for("index"))
    
    @app.route("/events/<event_id>")
    @login_required
    def event_detail(event_id: str):
        """Display detailed event information"""
        event_data = EventModel.get_event_detail(event_id)
        if not event_data:
            abort(404)
        
        template_data = {
            **event_data,
            'event_statuses': EVENT_STATUSES,
            'event_types': EVENT_TYPES,
            'dept_types': DEPT_TYPES,
            'can_edit': can_edit_event(event_data['meta']),
            'has_permission': has_permission
        }
        
        return render_template_string(DETAIL_TEMPLATE, **template_data)
    
    @app.route("/events/<event_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_event(event_id: str):
        """Edit existing event"""
        event_data = EventModel.get_event_detail(event_id)
        if not event_data:
            abort(404)
        
        if not can_edit_event(event_data['meta']):
            log_action("EDIT_PERMISSION_DENIED", f"Unauthorized edit attempt on event {event_id}")
            flash("ليس لديك صلاحية لتعديل هذه الفعالية", "error")
            return redirect(url_for("event_detail", event_id=event_id))
        
        if request.method == "POST":
            success, message = EventModel.update_event(event_id, request.form)
            if success:
                flash(message, "success")
                return redirect(url_for("event_detail", event_id=event_id))
            else:
                flash(message, "error")
        
        template_data = {
            'event_id': event_id,
            'meta': event_data['meta'],
            'event_statuses': EVENT_STATUSES,
            'event_types': EVENT_TYPES,
            'dept_types': DEPT_TYPES
        }
        
        return render_template_string(EDIT_TEMPLATE, **template_data)
    
    @app.route("/api/events/<event_id>/tasks", methods=["POST"])
    @login_required
    def update_task_status(event_id: str):
        """Update task completion status"""
        event_data = EventModel.get_event_detail(event_id)
        if not event_data:
            return jsonify({"error": "Event not found"}), 404
        
        if not can_edit_event(event_data['meta']):
            log_action("TASK_UPDATE_DENIED", f"Unauthorized task update attempt on event {event_id}")
            return jsonify({"error": "Permission denied"}), 403
        
        try:
            data = request.get_json()
            task_index = data.get("task_index")
            completed = data.get("completed", False)
            
            if not isinstance(task_index, int) or task_index < 0:
                return jsonify({"error": "Invalid task index"}), 400
            
            success, message, result_data = EventModel.update_task_status(event_id, task_index, completed)
            
            if success:
                return jsonify({
                    "success": True,
                    **result_data
                })
            else:
                return jsonify({"error": message}), 500
                
        except Exception as e:
            log_action("TASK_UPDATE_ERROR", f"Error updating task: {str(e)}")
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route("/download/<event_id>/<path:filename>")
    @login_required
    def download_file(event_id: str, filename: str):
        """Download uploaded file"""
        event_id = sanitize_input(event_id, 100)
        filename = secure_filename(filename)
        
        event_dir = Config.DATA_DIR / event_id
        if not event_dir.exists():
            abort(404)
        
        directory = event_dir / Config.UPLOAD_SUBDIR
        file_path = directory / filename
        
        if not file_path.exists() or not file_path.is_file():
            abort(404)
        
        # Check if file is in the allowed directory (prevent directory traversal)
        try:
            file_path.resolve().relative_to(directory.resolve())
        except ValueError:
            abort(403)
        
        log_action("FILE_DOWNLOADED", f"Downloaded file {filename} from event {event_id}")
        return send_from_directory(directory, filename, as_attachment=True)
    
    @app.route("/view/<event_id>/<path:filename>")
    @login_required
    def view_file(event_id: str, filename: str):
        """View uploaded file in browser"""
        event_id = sanitize_input(event_id, 100)
        filename = secure_filename(filename)
        
        event_dir = Config.DATA_DIR / event_id
        if not event_dir.exists():
            abort(404)
        
        directory = event_dir / Config.UPLOAD_SUBDIR
        file_path = directory / filename
        
        if not file_path.exists() or not file_path.is_file():
            abort(404)
        
        # Check if file is in the allowed directory (prevent directory traversal)
        try:
            file_path.resolve().relative_to(directory.resolve())
        except ValueError:
            abort(403)
        
        log_action("FILE_VIEWED", f"Viewed file {filename} from event {event_id}")
        return send_from_directory(directory, filename)
    
    @app.route("/delete/<event_id>", methods=["POST"])
    @login_required
    @permission_required("delete")
    def delete_event(event_id: str):
        """Delete an event"""
        success, message = EventModel.delete_event(event_id)
        flash(message, "success" if success else "error")
        return redirect(url_for("index"))
    
    @app.route("/manage-users", methods=["GET"])
    @login_required
    @permission_required("manage_users")
    def manage_users():
        """User management page"""
        users = get_all_users()
        return render_template_string(
            USER_MANAGEMENT_TEMPLATE,
            users=users,
            user_roles=USER_ROLES
        )
    
    @app.route("/create-user", methods=["POST"])
    @login_required
    @permission_required("manage_users")
    def create_user_route():
        """Create new user route"""
        username = sanitize_input(request.form.get("username", "").strip(), 50)
        password = request.form.get("password", "")
        full_name = sanitize_input(request.form.get("full_name", "").strip(), 100)
        email = sanitize_input(request.form.get("email", "").strip(), 100)
        role = request.form.get("role", "viewer")
        
        if not all([username, password, full_name, email]):
            flash("جميع الحقول مطلوبة", "error")
            return redirect(url_for("manage_users"))
        
        if len(username) < 3:
            flash("اسم المستخدم يجب أن يكون 3 أحرف على الأقل", "error")
            return redirect(url_for("manage_users"))
            
        if len(password) < 6:
            flash("كلمة المرور يجب أن تكون 6 أحرف على الأقل", "error")
            return redirect(url_for("manage_users"))
        
        if not validate_email(email):
            flash("البريد الإلكتروني غير صحيح", "error")
            return redirect(url_for("manage_users"))
        
        if create_user(username, password, full_name, email, role):
            flash(f"تم إنشاء المستخدم {username} بنجاح!", "success")
        else:
            flash("اسم المستخدم موجود بالفعل أو حدث خطأ", "error")
        
        return redirect(url_for("manage_users"))
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return render_template_string("""
        <div style="text-align: center; padding: 50px; font-family: 'Cairo', sans-serif;">
            <h1>404 - الصفحة غير موجودة</h1>
            <p><a href="{{url_for('index')}}">العودة للرئيسية</a></p>
        </div>
        """), 404
    
    @app.errorhandler(500)
    def internal_error(e):
        return render_template_string("""
        <div style="text-align: center; padding: 50px; font-family: 'Cairo', sans-serif;">
            <h1>500 - خطأ في الخادم</h1>
            <p><a href="{{url_for('index')}}">العودة للرئيسية</a></p>
        </div>
        """), 500