from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.audit import AuditLog
from app.core.deps import roles
router=APIRouter(prefix="/audit-logs",tags=["Audit Logs"])
@router.get("")
def list_(db:Session=Depends(get_db),u=Depends(roles("Super Admin"))):return db.query(AuditLog).order_by(AuditLog.created_at.desc()).limit(500).all()
