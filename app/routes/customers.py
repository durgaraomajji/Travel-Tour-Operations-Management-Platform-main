from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.common import CustomerIn
from app.core.deps import roles, current_user
from app.core.security import hash_password

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.post("")
def create(
    d: CustomerIn,
    db: Session = Depends(get_db),
    u=Depends(roles("Super Admin", "Tour Manager", "Booking Agent"))
):
    existing = db.query(User).filter(User.email == d.email).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Email exists"
        )

    data = d.model_dump()

    password = data.pop("password", None)

    user = User(
        **data,
        password_hash=hash_password(password or "Welcome@123"),
        role="Customer"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


@router.get("")
def list_(
    name: str = None,
    email: str = None,
    phone: str = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    u=Depends(roles("Super Admin", "Tour Manager", "Booking Agent"))
):
    q = db.query(User).filter(
        User.role == "Customer"
    )

    if name:
        q = q.filter(
            User.name.ilike(f"%{name}%")
        )

    if email:
        q = q.filter(
            User.email.ilike(f"%{email}%")
        )

    if phone:
        q = q.filter(
            User.phone.ilike(f"%{phone}%")
        )

    return q.offset(
        (page - 1) * limit
    ).limit(limit).all()


@router.get("/{id}")
def get_customer(
    id: int,
    db: Session = Depends(get_db),
    u=Depends(current_user)
):
    user = db.get(User, id)

    if not user or user.role != "Customer":
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    if u.role == "Customer" and u.id != id:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return user


@router.put("/{id}")
def update(
    id: int,
    d: CustomerIn,
    db: Session = Depends(get_db),
    u=Depends(current_user)
):
    user = db.get(User, id)

    if not user or user.role != "Customer":
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    if u.role == "Customer" and u.id != id:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    data = d.model_dump()

    password = data.pop("password", None)

    for key, value in data.items():
        if hasattr(user, key):
            setattr(user, key, value)

    if password:
        user.password_hash = hash_password(password)

    db.commit()
    db.refresh(user)

    return user