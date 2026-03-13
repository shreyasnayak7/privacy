# crud.py
from sqlalchemy.orm import Session
from . import models, schemas
from .auth import get_password_hash

def create_org(db: Session, org_in: schemas.OrganizationCreate):
    org = models.Organization(name=org_in.name, contact_email=org_in.contact_email, metadata=org_in.metadata)
    db.add(org)
    db.commit()
    db.refresh(org)
    return org

def list_orgs(db: Session, pending_only: bool = False):
    q = db.query(models.Organization)
    if pending_only:
        q = q.filter(models.Organization.approved == False)
    return q.all()

def set_org_approval(db: Session, org_id: int, approved: bool):
    org = db.query(models.Organization).filter(models.Organization.org_id == org_id).first()
    if not org:
        return None
    org.approved = approved
    db.add(org)
    db.commit()
    db.refresh(org)
    return org

def create_admin_user(db: Session, username: str, password: str):
    hashed = get_password_hash(password)
    user = models.AdminUser(username=username, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def create_training_job(db: Session, job_in: schemas.TrainingJobCreate):
    job = models.TrainingJob(name=job_in.name, model_type=job_in.model_type, privacy_budget=job_in.privacy_budget, training_rounds=job_in.training_rounds)
    db.add(job)
    db.commit()
    db.refresh(job)
    return job

def list_jobs(db: Session):
    return db.query(models.TrainingJob).order_by(models.TrainingJob.created_at.desc()).all()

def update_job_status(db: Session, job_id: int, status: str):
    job = db.query(models.TrainingJob).filter(models.TrainingJob.job_id == job_id).first()
    if not job:
        return None
    job.status = status
    db.add(job)
    db.commit()
    db.refresh(job)
    return job

def create_model_version(db: Session, job_id: int, path: str, version: int):
    mv = models.ModelVersion(job_id=job_id, path=path, version=version)
    db.add(mv)
    db.commit()
    db.refresh(mv)
    return mv

def add_audit_log(db: Session, action: str, actor: str = None, details: dict = {}):
    log = models.AuditLog(action=action, actor=actor, details=details)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log