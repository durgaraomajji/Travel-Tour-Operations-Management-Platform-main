from sqlalchemy import Column,Integer,String,Float,ForeignKey
from app.database import Base
class Activity(Base):
    __tablename__="activities"
    id=Column(Integer,primary_key=True); package_id=Column(Integer,ForeignKey("tour_packages.id",ondelete="CASCADE"),nullable=False,index=True); activity_name=Column(String(150),nullable=False); location=Column(String(200)); duration=Column(String(50)); price=Column(Float,default=0); capacity=Column(Integer,nullable=False)

class ActivityReservation(Base):
    __tablename__="activity_reservations"
    id=Column(Integer,primary_key=True)
    activity_id=Column(Integer,ForeignKey("activities.id",ondelete="CASCADE"),nullable=False,index=True)
    booking_id=Column(Integer,ForeignKey("bookings.id",ondelete="CASCADE"),nullable=False,index=True)
    quantity=Column(Integer,nullable=False)
