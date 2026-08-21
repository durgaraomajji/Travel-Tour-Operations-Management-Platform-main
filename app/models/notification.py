from sqlalchemy import Column,Integer,String,Text,DateTime,ForeignKey
from datetime import datetime
from app.database import Base
class Notification(Base):
    __tablename__="notifications"
    id=Column(Integer,primary_key=True); user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False,index=True); notification_type=Column(String(80),nullable=False); message=Column(Text,nullable=False); is_read=Column(String(10),default="No"); created_at=Column(DateTime,default=datetime.utcnow)
