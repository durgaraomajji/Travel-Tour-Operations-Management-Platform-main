from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.common import RegisterIn, TokenOut, PasswordChange
from app.core.security import (
    hash_password,
    verify_password,
    access_token,
    refresh_token,
    decode
)
from app.core.deps import current_user, roles


router = APIRouter(prefix="/auth", tags=["Authentication"])

VALID_ROLES = {
    "Super Admin",
    "Tour Manager",
    "Booking Agent",
    "Customer",
    "Tour Guide"
}


@router.post("/register")
def register(
    data: RegisterIn,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    if data.role not in VALID_ROLES:
        raise HTTPException(
            status_code=400,
            detail="Invalid role"
        )

    user = User(
        **data.model_dump(exclude={"password"}),
        password_hash=hash_password(data.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


@router.post(
    "/login",
    response_model=TokenOut
)
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == form.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        form.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="Account inactive"
        )

    return TokenOut(
        access_token=access_token(
            user.id,
            user.role
        ),
        refresh_token=refresh_token(
            user.id,
            user.role
        )
    )


@router.post(
    "/refresh",
    response_model=TokenOut
)
def refresh(
    refresh_token_value: str,
    db: Session = Depends(get_db)
):
    payload = decode(refresh_token_value)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    user_id = payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )

    user = db.get(
        User,
        int(user_id)
    )

    if not user or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="Invalid user"
        )

    return TokenOut(
        access_token=access_token(
            user.id,
            user.role
        ),
        refresh_token=refresh_token(
            user.id,
            user.role
        )
    )


@router.get("/me")
def me(
    user=Depends(current_user)
):
    return user


@router.put("/change-password")
def change_password(
    data: PasswordChange,
    user=Depends(current_user),
    db: Session = Depends(get_db)
):
    if not verify_password(
        data.old_password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=400,
            detail="Old password incorrect"
        )

    user.password_hash = hash_password(
        data.new_password
    )

    db.commit()

    return {
        "message": "Password changed successfully"
    }


@router.put("/users/{user_id}/activate")
def activate(
    user_id: int,
    user=Depends(roles("Super Admin")),
    db: Session = Depends(get_db)
):
    target_user = db.get(
        User,
        user_id
    )

    if not target_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    target_user.is_active = True

    db.commit()

    return {
        "message": "Account activated"
    }


@router.put("/users/{user_id}/deactivate")
def deactivate(
    user_id: int,
    user=Depends(roles("Super Admin")),
    db: Session = Depends(get_db)
):
    target_user = db.get(
        User,
        user_id
    )

    if not target_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    target_user.is_active = False

    db.commit()

    return {
        "message": "Account deactivated"
    }