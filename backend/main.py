import os
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client, Client


# ============================================================
# ENVIRONMENT
# ============================================================

load_dotenv(override=True)

SUPABASE_URL = os.getenv("SUPABASE_URL", "").strip()
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "").strip()


# ============================================================
# FASTAPI APP
# ============================================================

app = FastAPI(
    title="SAATHI API",
    version="1.0.0",
    description="SAATHI worker-employer backend API"
)


# ============================================================
# SUPABASE CONNECTION
# ============================================================

if not SUPABASE_URL:
    raise RuntimeError("SUPABASE_URL is missing in .env")

if not SUPABASE_KEY:
    raise RuntimeError("SUPABASE_KEY is missing in .env")

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)


# ============================================================
# MODELS
# ============================================================

class WorkerCreate(BaseModel):
    name: str
    phone: Optional[str] = None
    skill: Optional[str] = None
    location: Optional[str] = None


class EmployerCreate(BaseModel):
    name: str
    phone: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None


class JobCreate(BaseModel):
    employer_id: Optional[str] = None
    title: str
    description: Optional[str] = None
    wage: Optional[float] = None
    location: Optional[str] = None
    status: Optional[str] = "open"


class PaymentCreate(BaseModel):
    worker_id: Optional[str] = None
    job_id: Optional[str] = None
    amount: float
    status: Optional[str] = "pending"


class ComplaintCreate(BaseModel):
    worker_id: Optional[str] = None
    employer_id: Optional[str] = None
    job_id: Optional[str] = None
    description: str
    status: Optional[str] = "open"


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health():
    return {
        "status": "ok",
        "message": "SAATHI backend is running"
    }


# ============================================================
# WORKERS
# ============================================================

@app.get("/workers")
def get_workers():
    try:
        response = supabase.table("workers").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not fetch workers: {str(e)}"
        )


@app.post("/workers")
def create_worker(worker: WorkerCreate):
    try:
        response = (
            supabase
            .table("workers")
            .insert(worker.model_dump(exclude_none=True))
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not create worker: {str(e)}"
        )


# ============================================================
# EMPLOYERS
# ============================================================

@app.get("/employers")
def get_employers():
    try:
        response = supabase.table("employers").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not fetch employers: {str(e)}"
        )


@app.post("/employers")
def create_employer(employer: EmployerCreate):
    try:
        response = (
            supabase
            .table("employers")
            .insert(employer.model_dump(exclude_none=True))
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not create employer: {str(e)}"
        )


# ============================================================
# JOBS
# ============================================================

@app.get("/jobs")
def get_jobs():
    try:
        response = supabase.table("jobs").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not fetch jobs: {str(e)}"
        )


@app.post("/jobs")
def create_job(job: JobCreate):
    try:
        response = (
            supabase
            .table("jobs")
            .insert(job.model_dump(exclude_none=True))
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not create job: {str(e)}"
        )


# ============================================================
# PAYMENTS
# ============================================================

@app.get("/payments")
def get_payments():
    try:
        response = supabase.table("payments").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not fetch payments: {str(e)}"
        )


@app.post("/payments")
def create_payment(payment: PaymentCreate):
    try:
        response = (
            supabase
            .table("payments")
            .insert(payment.model_dump(exclude_none=True))
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not create payment: {str(e)}"
        )


# ============================================================
# COMPLAINTS / MEDIATION
# ============================================================

@app.get("/complaints")
def get_complaints():
    try:
        response = supabase.table("complaints").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not fetch complaints: {str(e)}"
        )


@app.post("/complaints")
def create_complaint(complaint: ComplaintCreate):
    try:
        response = (
            supabase
            .table("complaints")
            .insert(complaint.model_dump(exclude_none=True))
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not create complaint: {str(e)}"
        )


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():
    return {
        "message": "SAATHI API is running",
        "docs": "/docs",
        "health": "/health"
    }