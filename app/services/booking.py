from fastapi import HTTPException
from app.models.package import TourPackage
from app.models.booking import Booking
from app.services.audit import log
from app.services.notification import booking_confirmation,tour_cancellation

def create(db,data,user_id):
    p=db.get(TourPackage,data.package_id)
    if not p or p.is_deleted: raise HTTPException(404,"Package not found")
    if p.status in {"Cancelled","Completed","Full"}: raise HTTPException(400,"Package cannot accept bookings")
    if data.number_of_travelers>p.available_slots: raise HTTPException(400,"Prevented overbooking: insufficient slots")
    duplicate=db.query(Booking).filter(Booking.customer_id==data.customer_id,Booking.package_id==data.package_id,Booking.booking_status.in_(["Pending","Confirmed"])).first()
    if duplicate: raise HTTPException(409,"Customer already has an active booking for this package")
    base=p.base_price*data.number_of_travelers; discount=data.discount
    if discount>base: raise HTTPException(400,"Discount cannot exceed base amount")
    tax=data.tax if data.tax is not None else round(base*0.05,2)
    total=round(base+tax-discount,2)
    b=Booking(customer_id=data.customer_id,package_id=p.id,number_of_travelers=data.number_of_travelers,base_amount=base,discount=discount,tax=tax,total_amount=total,booking_status="Pending")
    db.add(b); db.flush(); log(db,user_id,"CREATE","Booking",b.id); db.commit(); db.refresh(b); return b

def confirm(db,b,user_id):
    p=db.get(TourPackage,b.package_id)
    if b.booking_status=="Confirmed":return b
    if b.booking_status!="Pending":raise HTTPException(400,"Booking is not pending")
    if p.available_slots<b.number_of_travelers:raise HTTPException(400,"Insufficient slots")
    p.available_slots-=b.number_of_travelers
    if p.available_slots==0:p.status="Full"
    b.booking_status="Confirmed"; booking_confirmation(db,b.customer_id,b.id); log(db,user_id,"CONFIRM","Booking",b.id); db.commit(); db.refresh(b); return b

def cancel(db,b,p,user_id):
    if b.booking_status=="Cancelled":raise HTTPException(400,"Booking already cancelled")
    if b.booking_status=="Confirmed":
        p.available_slots=min(p.max_capacity,p.available_slots+b.number_of_travelers)
        if p.status=="Full":p.status="Published"
    b.booking_status="Cancelled"; tour_cancellation(db,b.customer_id,b.id); log(db,user_id,"CANCEL","Booking",b.id); db.commit(); db.refresh(b); return b
