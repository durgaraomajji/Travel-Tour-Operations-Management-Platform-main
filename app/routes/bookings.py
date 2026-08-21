from fastapi import APIRouter,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.booking import Booking
from app.models.package import TourPackage
from app.models.payment import Payment
from app.schemas.common import BookingIn,CancelIn
from app.core.deps import current_user,roles
from app.services.booking import create,confirm,cancel
from app.services.cancellation import record
from app.services.notification import refund_processing
router=APIRouter(prefix="/bookings",tags=["Bookings"])
@router.post("")
def create_(d:BookingIn,db:Session=Depends(get_db),u=Depends(current_user)):
    if u.role=="Customer" and d.customer_id!=u.id:raise HTTPException(403,"Customers can book only for themselves")
    return create(db,d,u.id)
@router.get("")
def list_(booking_status=None,payment_status=None,booking_date_from=None,booking_date_to=None,page:int=Query(1,ge=1),limit:int=Query(10,ge=1,le=100),sort_order="desc",db:Session=Depends(get_db),u=Depends(current_user)):
    q=db.query(Booking)
    if u.role=="Customer":q=q.filter(Booking.customer_id==u.id)
    if booking_status:q=q.filter(Booking.booking_status==booking_status)
    if payment_status:q=q.join(Payment,Payment.booking_id==Booking.id).filter(Payment.payment_status==payment_status)
    if booking_date_from:q=q.filter(Booking.booking_date>=booking_date_from)
    if booking_date_to:q=q.filter(Booking.booking_date<=booking_date_to)
    q=q.order_by(Booking.booking_date.desc() if sort_order=="desc" else Booking.booking_date.asc())
    return q.offset((page-1)*limit).limit(limit).all()
@router.get("/{id}")
def get(id:int,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    return b
@router.put("/{id}/cancel")
@router.post("/{id}/cancel")
def cancel_(id:int,d:CancelIn,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    p=db.get(TourPackage,b.package_id); cancel(db,b,p,u.id); c=record(db,b,p,d.reason)
    # eligible refund is based on paid amount, capped at paid amount
    paid=sum(x.amount for x in db.query(Payment).filter(Payment.booking_id==b.id,Payment.payment_status=="Success").all())
    c.refund_amount=min(c.refund_amount,paid)
    if c.refund_amount>0: refund_processing(db,b.customer_id,b.id,c.refund_amount)
    db.commit();db.refresh(c)
    return {"booking":b,"cancellation":c}
@router.put("/{id}/confirm")
def confirm_(id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager","Booking Agent"))):
    b=db.get(Booking,id)
    if not b:raise HTTPException(404,"Booking not found")
    return confirm(db,b,u.id)
@router.put("/{id}/complete")
def complete(id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager","Booking Agent"))):
    b=db.get(Booking,id)
    if not b:raise HTTPException(404,"Booking not found")
    if b.booking_status!="Confirmed":raise HTTPException(400,"Only confirmed bookings can be completed")
    b.booking_status="Completed";db.commit();db.refresh(b);return b
