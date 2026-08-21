from datetime import datetime, timedelta, timezone

from argon2 import PasswordHasher
from jose import JWTError, jwt

from app.config import settings


ALGORITHM = "HS256"

password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(
    password: str,
    hashed: str
) -> bool:
    try:
        return password_hasher.verify(
            hashed,
            password
        )
    except Exception:
        return False


def make_token(
    user_id: int,
    role: str,
    kind: str,
    minutes: int = None,
    days: int = None
) -> str:

    if minutes is not None:
        expires = timedelta(minutes=minutes)
    elif days is not None:
        expires = timedelta(days=days)
    else:
        raise ValueError("Token expiration is required")

    expire = datetime.now(timezone.utc) + expires

    payload = {
        "sub": str(user_id),
        "role": role,
        "type": kind,
        "exp": expire
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=ALGORITHM
    )


def access_token(
    user_id: int,
    role: str
) -> str:
    return make_token(
        user_id=user_id,
        role=role,
        kind="access",
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )


def refresh_token(
    user_id: int,
    role: str
) -> str:
    return make_token(
        user_id=user_id,
        role=role,
        kind="refresh",
        days=settings.REFRESH_TOKEN_EXPIRE_DAYS
    )


def decode(token: str):
    try:
        return jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[ALGORITHM]
        )
    except JWTError:
        return None