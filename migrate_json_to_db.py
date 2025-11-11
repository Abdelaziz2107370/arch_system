#!/usr/bin/env python3
import os
import json
from datetime import datetime, date
from pathlib import Path

from flask import Flask
from config import Config
from app import db
from db_models import User, Event, Task, Attachment, AuditLog

# --- helpers ---

def parse_date(s):
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None

def load_json(path: Path):
    if not path.exists():
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None

def find_events(data_root: Path):
    events_dir = data_root / "events"
    if not events_dir.exists():
        return []
    return [p for p in events_dir.iterdir() if p.is_dir()]

# --- main ---

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    return app

def migrate(data_root: Path):
    with app.app_context():
        # 1) Users: pull from DEFAULT_USERS (config) or from your JSON if you have users.json
        from config import DEFAULT_USERS
        for u in DEFAULT_USERS:
            if not User.query.filter_by(username=u["username"]).first():
                db.session.add(User(
                    username=u["username"],
                    password_hash=u["password"],  # NOTE: replace with actual hashed value if you have it
                    full_name=u.get("full_name") or u["username"],
                    email=u.get("email"),
                    role=u.get("role","viewer"),
                ))
        db.session.commit()

        # 2) Events
        for event_path in find_events(data_root):
            meta = load_json(event_path / "metadata.json") or {}
            files = load_json(event_path / "files.json") or []
            tasks = load_json(event_path / "tasks.json") or meta.get("tasks") or []
            audits= load_json(event_path / "audit.json") or []

            slug = meta.get("slug") or event_path.name
            name = meta.get("name") or slug

            e = Event(
                slug=slug,
                name=name,
                description=meta.get("description"),
                event_type=meta.get("type") or meta.get("event_type"),
                department=meta.get("department"),
                status=meta.get("status"),
                preparation_start=parse_date(meta.get("preparation_start_date")),
                preparation_end=parse_date(meta.get("preparation_end_date")),
                event_start=parse_date(meta.get("event_start_date")),
                event_end=parse_date(meta.get("event_end_date")),
                organizer_name=meta.get("organizer_name"),
                organizer_phone=meta.get("organizer_phone"),
                organizer_email=meta.get("organizer_email"),
                location=meta.get("location"),
                created_by=None,
            )
            db.session.add(e)
            db.session.flush()  # to get e.id

            # tasks
            for t in tasks:
                if not isinstance(t, dict):
                    # could be plain strings in older files
                    t = {"title": str(t), "completed": False}
                db.session.add(Task(
                    event_id=e.id,
                    title=t.get("title") or t.get("name") or "Task",
                    assignee=t.get("assignee"),
                    priority=t.get("priority"),
                    due_date=parse_date(t.get("due_date")),
                    completed=bool(t.get("completed", False)),
                    notes=t.get("notes"),
                ))

            # files/attachments
            for f in files:
                db.session.add(Attachment(
                    event_id=e.id,
                    filename=f.get("filename") or f.get("name") or "",
                    stored_path=f.get("path") or "",
                    size_bytes=f.get("size"),
                    content_type=f.get("content_type"),
                    uploaded_by=f.get("uploaded_by"),
                ))

            # audits
            for a in audits:
                db.session.add(AuditLog(
                    event_id=e.id,
                    username=a.get("user"),
                    action=a.get("action") or a.get("type"),
                    details=a.get("details") or a.get("message"),
                    created_at=datetime.fromisoformat(a.get("created_at")) if a.get("created_at") else datetime.utcnow()
                ))

        db.session.commit()
        print("Migration completed.")

if __name__ == "__main__":
    # guess your data folder as ./data (adjust if different)
    data_root = Path(__file__).parent / "data"
    app = create_app()
    migrate(data_root)
