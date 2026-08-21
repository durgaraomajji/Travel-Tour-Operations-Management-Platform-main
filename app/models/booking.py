from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(
        Integer,
        primary_key=True
    )

    customer_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    package_id = Column(
        Integer,
        ForeignKey("tour_packages.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    booking_date = Column(
        DateTime,
        default=datetime.utcnow,
        index=True
    )

    number_of_travelers = Column(
        Integer,
        nullable=False
    )

    base_amount = Column(
        Float,
        nullable=False
    )

    discount = Column(
        Float,
        default=0
    )

    tax = Column(
        Float,
        default=0
    )

    total_amount = Column(
        Float,
        nullable=False
    )

    booking_status = Column(
        String(30),
        default="Pending",
        index=True
    )

    # Relationship with User/Customer
    customer = relationship(
        "User",
        foreign_keys=[customer_id]
    )

    # Relationship with TourPackage
    package = relationship(
        "TourPackage"
    )

    # Relationship with HotelReservation
    hotel_reservations = relationship(
        "HotelReservation",
        back_populates="booking",
        cascade="all, delete-orphan"
    )