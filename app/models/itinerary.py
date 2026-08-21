from sqlalchemy import Column,Integer,String,Text,Time,ForeignKey,UniqueConstraint
from app.database import Base
class Itinerary(Base):
    __tablename__="itineraries"
    id=Column(Integer,primary_key=True); package_id=Column(Integer,ForeignKey("tour_packages.id",ondelete="CASCADE"),nullable=False,index=True); day_number=Column(Integer,nullable=False); title=Column(String(200),nullable=False); description=Column(Text); location=Column(String(200)); start_time=Column(Time); end_time=Column(Time)
    __table_args__=(UniqueConstraint("package_id","day_number",name="uq_itinerary_day"),)
