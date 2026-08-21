from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Index, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database import Base


class Hotel(Base):
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)
    hotel_name = Column(String(200), nullable=False)
    destination_id = Column(
        Integer,
        ForeignKey("destinations.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )
    address = Column(String(300))
    rating = Column(Float, default=0)
    contact_number = Column(String(30))

    destination = relationship(
        "Destination",
        back_populates="hotels"
    )

    rooms = relationship(
        "Room",
        back_populates="hotel",
        cascade="all, delete-orphan"
    )


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    hotel_id = Column(
        Integer,
        ForeignKey("hotels.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    room_type = Column(String(80), nullable=False)
    room_number = Column(String(50), nullable=False)
    price_per_night = Column(Float, nullable=False)
    capacity = Column(Integer, nullable=False)
    availability_status = Column(
        String(30),
        default="Available",
        nullable=False,
        index=True
    )

    hotel = relationship(
        "Hotel",
        back_populates="rooms"
    )

    reservations = relationship(
        "HotelReservation",
        back_populates="room"
    )

    __table_args__ = (
        UniqueConstraint(
            "hotel_id",
            "room_number",
            name="uq_hotel_room_number"
        ),
        Index(
            "ix_rooms_hotel_availability",
            "hotel_id",
            "availability_status"
        ),
    )


class HotelReservation(Base):
    __tablename__ = "hotel_reservations"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(
        Integer,
        ForeignKey("bookings.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    room_id = Column(
        Integer,
        ForeignKey("rooms.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )
    check_in = Column(Date, nullable=False)
    check_out = Column(Date, nullable=False)
    number_of_rooms = Column(Integer, nullable=False, default=1)
    total_amount = Column(Float, nullable=False)

    booking = relationship(
        "Booking",
        back_populates="hotel_reservations"
    )

    room = relationship(
        "Room",
        back_populates="reservations"
    )

    __table_args__ = (
        Index(
            "ix_hotel_reservation_dates",
            "room_id",
            "check_in",
            "check_out"
        ),
    )