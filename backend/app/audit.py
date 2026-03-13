# audit.py
from fastapi import Request, Depends
from .database import SessionLocal
from .crud import add_audit_log

def log_action(action: str, actor: str = None, details: dict = {}):
    db = SessionLocal()
    try:
        add_audit_log(db, action=action, actor=actor, details=details)
    finally:
        db.close()