from sqlalchemy import Column,Integer,Float,String,DateTime,ForeignKey
from datetime import datetime
from app.database import Base
class Cancellation(Base):
    __tablename__="cancellations"
    id=Column(Integer,primary_key=True); booking_id=Column(Integer,ForeignKey("bookings.id",ondelete="CASCADE"),nullable=False,index=True); reason=Column(String(500)); cancellation_date=Column(DateTime,default=datetime.utcnow); refund_percent=Column(Float,default=0); refund_amount=Column(Float,default=0)
