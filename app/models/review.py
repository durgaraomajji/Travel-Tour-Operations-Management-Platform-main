from sqlalchemy import Column,Integer,Text,DateTime,ForeignKey,CheckConstraint,UniqueConstraint
from datetime import datetime
from app.database import Base
class Review(Base):
    __tablename__="reviews"
    id=Column(Integer,primary_key=True); customer_id=Column(Integer,ForeignKey("users.id",ondelete="RESTRICT"),nullable=False); package_id=Column(Integer,ForeignKey("tour_packages.id",ondelete="RESTRICT"),nullable=False); booking_id=Column(Integer,ForeignKey("bookings.id",ondelete="RESTRICT"),nullable=False); rating=Column(Integer,nullable=False); review_text=Column(Text); created_at=Column(DateTime,default=datetime.utcnow); updated_at=Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    __table_args__=(UniqueConstraint("booking_id",name="uq_review_booking"),CheckConstraint("rating>=1 AND rating<=5",name="ck_review_rating"))
