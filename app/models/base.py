from sqlalchemy import Column,Boolean,DateTime
from datetime import datetime
from app.database import Base
class SoftDeleteMixin:
    is_deleted=Column(Boolean,default=False,nullable=False,index=True)
    deleted_at=Column(DateTime,nullable=True)
class TimestampMixin:
    created_at=Column(DateTime,default=datetime.utcnow,nullable=False)
    updated_at=Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow,nullable=False)
