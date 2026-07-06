from sqlalchemy.orm import Session

from app.models import User, Employee
from app.schemas import UserCreate


# -----------------------------
# User
# -----------------------------
def create_user(db: Session, user: UserCreate):
    db_user = User(
        name=user.name,
        email=user.email
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_users(db: Session):
    return db.query(User).all()


# -----------------------------
# Employee
# -----------------------------
def create_employee(db: Session, emp_id: str, secret: str):
    employee = Employee(
        emp_id=emp_id,
        secret=secret
    )

    db.add(employee)
    db.commit()
    db.refresh(employee)

    return employee


def get_employees(db: Session):
    return db.query(Employee).all()
