from fastapi import FastAPI, Depends, Form
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app import crud, schemas

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Python User App API",
    version="1.0.0",
    description="FastAPI backend for the Python User App"
)

# ------------------------------------------------------------
# Employee Demo Storage (In-Memory)
# ------------------------------------------------------------
employees = []

# ------------------------------------------------------------------
# CORS
# ------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------------------------------------------
# Root
# ------------------------------------------------------------------
@app.get("/")
def root():
    return {
        "message": "Python User App API is running"
    }


# ------------------------------------------------------------------
# Health Check
# ------------------------------------------------------------------
@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy"
    }


# ------------------------------------------------------------------
# Create User
# ------------------------------------------------------------------
@app.post("/api/v1/users", response_model=schemas.UserResponse)
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    return crud.create_user(db, user)


# ------------------------------------------------------------------
# Get All Users
# ------------------------------------------------------------------
@app.get("/api/v1/users", response_model=list[schemas.UserResponse])
def get_users(
    db: Session = Depends(get_db)
):
    return crud.get_users(db)


# ------------------------------------------------------------
# Employee Demo (CloudFront Field-Level Encryption)
# ------------------------------------------------------------

@app.post("/api/v1/employee", response_model=schemas.EmployeeResponse)
def create_employee(
    emp_id: str = Form(...),
    secret: str = Form(...),
    db: Session = Depends(get_db)
):
    return crud.create_employee(db, emp_id, secret)


@app.get("/api/v1/employees", response_model=list[schemas.EmployeeResponse])
def get_employees(
    db: Session = Depends(get_db)
):
    return crud.get_employees(db)
