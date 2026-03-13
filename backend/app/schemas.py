# schemas.py
from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any

class OrganizationCreate(BaseModel):
    name: str
    contact_email: Optional[EmailStr] = None
    metadata: Optional[Dict[str, Any]] = {}

class OrganizationOut(BaseModel):
    org_id: int
    name: str
    approved: bool
    registered_at: Optional[str]

    class Config:
        orm_mode = True

class AdminCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TrainingJobCreate(BaseModel):
    name: str
    model_type: str
    privacy_budget: Optional[str] = None
    training_rounds: int = 1

class TrainingJobOut(BaseModel):
    job_id: int
    name: str
    status: str

    class Config:
        orm_mode = True