# main.py
from fastapi import FastAPI, Depends
from . import models, database
from .admin_routes import router as admin_router
from .auth import oauth2_scheme
import os

app = FastAPI(title="Privacy-Preserving Platform - Admin")

# create tables
models.Base.metadata.create_all(bind=database.engine)

app.include_router(admin_router)

@app.get("/")
def root():
    return {"message": "Privacy Platform Admin API"}

# Optional: add simple health endpoint
@app.get("/health")
def health():
    return {"status": "ok"}