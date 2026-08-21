from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.base import SoftDeleteMixin, TimestampMixin


class Destination(Base, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "destinations"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False, index=True)
    country = Column(String(100), nullable=False, index=True)
    state = Column(String(100))
    description = Column(Text)
    best_season = Column(String(100), index=True)
    status = Column(String(30), default="Active", index=True)

    packages = relationship(
        "TourPackage",
        back_populates="destination"
    )

    hotels = relationship(
        "Hotel",
        back_populates="destination"
    )