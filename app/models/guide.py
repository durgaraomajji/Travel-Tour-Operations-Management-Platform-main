from sqlalchemy import Column,Integer,String,ForeignKey,Date
from app.database import Base
class Guide(Base):
    __tablename__="guides"
    id=Column(Integer,primary_key=True); name=Column(String(150),nullable=False); email=Column(String(255),unique=True,nullable=False); phone=Column(String(30)); specialization=Column(String(150)); availability_status=Column(String(30),default="Available")
class PackageGuide(Base):
    __tablename__="package_guides"
    id=Column(Integer,primary_key=True); package_id=Column(Integer,ForeignKey("tour_packages.id",ondelete="CASCADE"),nullable=False,index=True); guide_id=Column(Integer,ForeignKey("guides.id",ondelete="RESTRICT"),nullable=False,index=True)
