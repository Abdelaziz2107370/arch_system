#!/usr/bin/env python3
# Main Application File - Event Management System
# نظام إدارة الفعاليات - الملف الرئيسي

from flask import Flask
from config import Config
from models import init_default_users
from routes import register_routes        
from auth import csrf_protect, generate_csrf_token  
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # expose csrf_token() to Jinja templates:
    app.jinja_env.globals["csrf_token"] = generate_csrf_token
    # enforce CSRF on selected endpoints:
    app.before_request(csrf_protect)

    # ---- register all routes ----
    register_routes(app)                     

    return app


if __name__ == "__main__":
    app = create_app()
    
    # Initialize default users on first run
    init_default_users()
    
    print("نظام إدارة فعاليات قسم الفعاليات والبرامج الجامعية")
    print("=" * 60)
    print("الميزات:")
    print("• فترات تحضير منفصلة عن تواريخ الفعالية")
    print("• نظام أدوار متعدد المستويات")
    print("• تتبع المهام والتقدم")
    print("• رفع وإدارة الملفات")
    print("• أمان محسن")
    print("=" * 60)
    print("المستخدمين الافتراضيين:")
    print("المدير: admin / admin123")
    print("المنسق: coordinator / coord123")
    print("المشاهد: viewer / view123")
    print("=" * 60)
    print("للتشغيل:")
    print("1. pip install -r requirements.txt")
    print("2. python app.py")
    print("3. افتح المتصفح على: http://127.0.0.1:5000")
    print("=" * 60)
    
    try:
        app.run(debug=False, host='127.0.0.1', port=5000)
    except KeyboardInterrupt:
        print("\nتم إيقاف الخادم بنجاح")
    except Exception as e:
        print(f"خطأ في تشغيل الخادم: {e}")