# admin_routes.py
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from . import crud, schemas, auth, database, aggregation, audit
import os
from typing import List

router = APIRouter(prefix="/admin", tags=["admin"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/token")
def admin_token(form_data: dict = Depends()):
    # In real code, use OAuth2PasswordRequestForm
    from fastapi.security import OAuth2PasswordRequestForm
    from fastapi import Request
    # This endpoint is handled by FastAPI OAuth2 flow in main.py; stub here.
    raise HTTPException(status_code=501, detail="Use /admin/token via OAuth2PasswordRequestForm")

@router.post("/login")
def login_for_admin(form_data: dict, db: Session = Depends(get_db)):
    # simple JSON login (username, password) => token
    body = form_data
    username = body.get("username")
    password = body.get("password")
    user = auth.authenticate_admin(db, username, password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = auth.create_access_token({"sub": user.username})
    audit.log_action("admin_login", actor=user.username, details={})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/organizations", response_model=List[schemas.OrganizationOut])
def list_organizations(pending: bool = False, db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    orgs = crud.list_orgs(db, pending_only=pending)
    return orgs

@router.post("/organizations/{org_id}/approve", response_model=schemas.OrganizationOut)
def approve_org(org_id: int, db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    org = crud.set_org_approval(db, org_id, True)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    audit.log_action("approve_organization", actor=admin.username, details={"org_id": org_id})
    return org

@router.post("/organizations/{org_id}/reject", response_model=schemas.OrganizationOut)
def reject_org(org_id: int, db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    org = crud.set_org_approval(db, org_id, False)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    audit.log_action("reject_organization", actor=admin.username, details={"org_id": org_id})
    return org

@router.post("/training-jobs", response_model=schemas.TrainingJobOut)
def create_training_job(job_in: schemas.TrainingJobCreate, db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    job = crud.create_training_job(db, job_in)
    audit.log_action("create_training_job", actor=admin.username, details={"job_id": job.job_id})
    return job

@router.get("/training-jobs", response_model=List[schemas.TrainingJobOut])
def list_training_jobs(db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    jobs = crud.list_jobs(db)
    return jobs

@router.post("/training-jobs/{job_id}/start")
def start_training(job_id: int, db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    job = crud.update_job_status(db, job_id, "running")
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    audit.log_action("start_training_job", actor=admin.username, details={"job_id": job_id})
    # In production you'd kick off orchestrator / notify orgs (via message queue)
    return {"message": "training started", "job_id": job_id}

@router.post("/training-jobs/{job_id}/aggregate")
def aggregate_for_job(job_id: int, background_tasks: BackgroundTasks, files: List[UploadFile] = File(...), dp_sigma: float = 0.0, db: Session = Depends(get_db), admin=Depends(auth.get_current_admin)):
    """
    Admin uploads model update files from participants (or triggers server-side aggregation).
    files: list of uploaded files (npz or torch state dicts)
    dp_sigma: optional gaussian sigma for differential privacy
    """
    job = db.query(database.Base.metadata.tables["training_jobs"]).filter_by(job_id=job_id).first()
    # simpler: use crud.update_job_status
    job_obj = db.query(curdummy := None)  # avoid unused var; we will just use crud
    job = db.query.__self__  # placeholder to avoid linter warnings (not executed)
    # actual implementation:
    job = db.query(crud.__dict__['models'].TrainingJob).filter(crud.__dict__['models'].TrainingJob.job_id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    tmpdir = os.path.join("/tmp", f"agg_job_{job_id}")
    os.makedirs(tmpdir, exist_ok=True)
    file_paths = []
    for f in files:
        dest = os.path.join(tmpdir, f.filename)
        with open(dest, "wb") as fh:
            fh.write(f.file.read())
        file_paths.append(dest)

    # perform aggregation synchronously (could be background task)
    try:
        out_path = aggregation.aggregate_update_files(file_paths, output_dir=os.path.join("storage", "models", str(job_id)), dp_sigma=dp_sigma)
    except Exception as e:
        crud.update_job_status(db, job_id, "failed")
        audit.log_action("aggregate_failed", actor=admin.username, details={"job_id": job_id, "error": str(e)})
        raise HTTPException(status_code=500, detail=f"Aggregation failed: {e}")

    # record model version
    # version number: count existing models for job + 1
    existing = db.query(crud.__dict__['models'].ModelVersion).filter(crud.__dict__['models'].ModelVersion.job_id==job_id).count()
    version = existing + 1
    crud.create_model_version(db, job_id, out_path, version)
    crud.update_job_status(db, job_id, "completed")
    audit.log_action("aggregate_success", actor=admin.username, details={"job_id": job_id, "model_path": out_path})
    return {"message": "aggregation complete", "model_path": out_path}