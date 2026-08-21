from sqlalchemy import Column,Integer,Float,String,DateTime,ForeignKey
from datetime import datetime
from app.database import Base
class Payment(Base):
    __tablename__="payments"
    id=Column(Integer,primary_key=True); booking_id=Column(Integer,ForeignKey("bookings.id",ondelete="CASCADE"),nullable=False,index=True); amount=Column(Float,nullable=False); payment_method=Column(String(30),nullable=False); transaction_id=Column(String(150),unique=True,nullable=False,index=True); payment_status=Column(String(30),default="Pending",index=True); payment_date=Column(DateTime,default=datetime.utcnow)
