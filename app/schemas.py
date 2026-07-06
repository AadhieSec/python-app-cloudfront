from pydantic import BaseModel, EmailStr


# -----------------------------
# User
# -----------------------------
class UserCreate(BaseModel):
    name: str
    email: EmailStr


class UserResponse(UserCreate):
    id: int

    class Config:
        from_attributes = True


# -----------------------------
# Employee
# -----------------------------
class EmployeeResponse(BaseModel):
    id: int
    emp_id: str
    secret: str

    class Config:
        from_attributes = True
