from sqlalchemy import Column, Integer, String
from app.database import Base
from app.models.base import SoftDeleteMixin, TimestampMixin


class Customer(Base, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False, unique=True, index=True)
    phone = Column(String(30), nullable=False, index=True)
    address = Column(String(300))
    emergency_contact = Column(String(30))
    user_id = Column(Integer, nullable=True, index=True)