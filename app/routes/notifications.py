from fastapi import APIRouter,Depends,BackgroundTasks
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.notification import Notification
from app.services.background import notification_task
from app.core.deps import current_user,roles
router=APIRouter(prefix="/notifications",tags=["Notifications"])
@router.get("")
def list_(db:Session=Depends(get_db),u=Depends(current_user)):return db.query(Notification).filter(Notification.user_id==u.id).order_by(Notification.created_at.desc()).all()

@router.post("/upcoming-reminder/{booking_id}")
def upcoming(booking_id:int,background_tasks:BackgroundTasks,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager","Booking Agent"))):
    from app.models.booking import Booking
    b=db.get(Booking,booking_id)
    if not b: from fastapi import HTTPException; raise HTTPException(404,"Booking not found")
    background_tasks.add_task(notification_task,b.customer_id,"UPCOMING_TOUR_REMINDER",f"Upcoming tour reminder for booking {b.id}")
    return {"message":"Upcoming tour reminder queued"}
