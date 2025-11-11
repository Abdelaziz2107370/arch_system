from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from app import db  # uses the db created in app.py

# ---------- Users ----------

class User(db.Model):
    __tablename__ = "users"
    id           = db.Column(db.Integer, primary_key=True)
    username     = db.Column(db.String(50), unique=True, index=True, nullable=False)
    password_hash= db.Column(db.String(256), nullable=False)
    full_name    = db.Column(db.String(120), nullable=False)
    email        = db.Column(db.String(200), unique=True, index=True)
    role         = db.Column(db.String(32), nullable=False, index=True)   # admin, coordinator, reviewer, viewer
    is_locked    = db.Column(db.Boolean, default=False)
    failed_logins= db.Column(db.Integer, default=0)
    last_login_at= db.Column(db.DateTime)
    created_at   = db.Column(db.DateTime, default=datetime.utcnow)

    events_created = db.relationship("Event", backref="creator", lazy=True)

# ---------- Events ----------

class Event(db.Model):
    __tablename__ = "events"
    id                 = db.Column(db.Integer, primary_key=True)
    slug               = db.Column(db.String(64), unique=True, index=True, nullable=False)
    name               = db.Column(db.String(200), nullable=False, index=True)
    description        = db.Column(db.Text)
    event_type         = db.Column(db.String(64), index=True)     # from EVENT_TYPES
    department         = db.Column(db.String(64), index=True)     # from DEPT_TYPES
    status             = db.Column(db.String(64), index=True)     # from EVENT_STATUSES

    preparation_start  = db.Column(db.Date)
    preparation_end    = db.Column(db.Date)
    event_start        = db.Column(db.Date)
    event_end          = db.Column(db.Date)

    organizer_name     = db.Column(db.String(120))
    organizer_phone    = db.Column(db.String(64))
    organizer_email    = db.Column(db.String(200))

    location           = db.Column(db.String(200))
    budget             = db.Column(db.Numeric(12,2))
    created_by         = db.Column(db.Integer, db.ForeignKey("users.id"))
    created_at         = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at         = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    tasks   = db.relationship("Task", backref="event", cascade="all,delete-orphan", lazy=True)
    files   = db.relationship("Attachment", backref="event", cascade="all,delete-orphan", lazy=True)
    audits  = db.relationship("AuditLog", backref="event", cascade="all,delete-orphan", lazy=True)

# ---------- Tasks ----------

class Task(db.Model):
    __tablename__ = "tasks"
    id          = db.Column(db.Integer, primary_key=True)
    event_id    = db.Column(db.Integer, db.ForeignKey("events.id"), nullable=False, index=True)
    title       = db.Column(db.String(200), nullable=False)
    assignee    = db.Column(db.String(120))
    priority    = db.Column(db.String(16))    # low/med/high (optional)
    due_date    = db.Column(db.Date)
    completed   = db.Column(db.Boolean, default=False)
    notes       = db.Column(db.Text)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

# ---------- Attachments ----------

class Attachment(db.Model):
    __tablename__ = "attachments"
    id          = db.Column(db.Integer, primary_key=True)
    event_id    = db.Column(db.Integer, db.ForeignKey("events.id"), nullable=False, index=True)
    filename    = db.Column(db.String(255), nullable=False)
    stored_path = db.Column(db.String(512), nullable=False)   # local or S3 key
    size_bytes  = db.Column(db.BigInteger)
    content_type= db.Column(db.String(128))
    uploaded_by = db.Column(db.String(120))
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

# ---------- Audit log ----------

class AuditLog(db.Model):
    __tablename__ = "audit_logs"
    id          = db.Column(db.Integer, primary_key=True)
    event_id    = db.Column(db.Integer, db.ForeignKey("events.id"), index=True, nullable=True)
    username    = db.Column(db.String(64))
    action      = db.Column(db.String(64), index=True)
    details     = db.Column(db.Text)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow, index=True)
