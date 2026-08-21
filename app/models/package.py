from sqlalchemy import Column, Integer, String, Text, Float, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.base import SoftDeleteMixin, TimestampMixin


class TourPackage(Base, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "tour_packages"

    id = Column(Integer, primary_key=True)
    package_name = Column(String(200), nullable=False, index=True)
    destination_id = Column(
        Integer,
        ForeignKey("destinations.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )
    description = Column(Text)
    duration_days = Column(Integer, nullable=False)
    base_price = Column(Float, nullable=False)
    max_capacity = Column(Integer, nullable=False)
    available_slots = Column(Integer, nullable=False)
    start_date = Column(Date, nullable=False, index=True)
    end_date = Column(Date, nullable=False)
    status = Column(String(30), default="Draft", index=True)

    destination = relationship(
        "Destination",
        back_populates="packages"
    )