from sqlalchemy import Column,Integer,String,Date,ForeignKey,Text
from app.database import Base
class Traveler(Base):
    __tablename__="travelers"
    id=Column(Integer,primary_key=True); booking_id=Column(Integer,ForeignKey("bookings.id",ondelete="CASCADE"),nullable=False,index=True); full_name=Column(String(150),nullable=False); date_of_birth=Column(Date); gender=Column(String(30)); passport_number=Column(String(100)); nationality=Column(String(100)); special_requirements=Column(Text)
