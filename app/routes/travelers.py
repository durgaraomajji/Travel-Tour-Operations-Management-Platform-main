from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.booking import Booking
from app.models.traveler import Traveler
from app.schemas.common import TravelerIn
from app.core.deps import current_user
router=APIRouter(prefix="/travelers",tags=["Travelers"])
@router.post("/bookings/{booking_id}/travelers")
def add(booking_id:int,d:TravelerIn,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,booking_id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    if db.query(Traveler).filter(Traveler.booking_id==booking_id).count()>=b.number_of_travelers:raise HTTPException(400,"Traveler limit exceeded")
    x=Traveler(booking_id=booking_id,**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("/bookings/{booking_id}/travelers")
def list_(booking_id:int,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,booking_id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    return db.query(Traveler).filter(Traveler.booking_id==booking_id).all()
@router.put("/travelers/{id}")
def update(id:int,d:TravelerIn,db:Session=Depends(get_db),u=Depends(current_user)):
    x=db.get(Traveler,id)
    if not x:raise HTTPException(404,"Traveler not found")
    b=db.get(Booking,x.booking_id)
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    for k,v in d.model_dump().items():setattr(x,k,v)
    db.commit();db.refresh(x);return x
