from fastapi import APIRouter,Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.booking import Booking
from app.models.payment import Payment
from app.models.destination import Destination
from app.models.package import TourPackage
from app.models.cancellation import Cancellation
from app.core.deps import roles
router=APIRouter(prefix="/reports",tags=["Reports"])
@router.get("/daily-bookings")
def daily(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    rows=db.query(func.date(Booking.booking_date),func.count(Booking.id)).group_by(func.date(Booking.booking_date)).order_by(func.date(Booking.booking_date).desc()).all();return [{"date":str(a),"bookings":b} for a,b in rows]
@router.get("/monthly-revenue")
def monthly(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    rows=db.query(Payment).filter(Payment.payment_status=="Success").all(); totals={}
    for p in rows:
        key=p.payment_date.strftime("%Y-%m")
        totals[key]=totals.get(key,0)+p.amount
    return [{"month":k,"revenue":round(v,2)} for k,v in sorted(totals.items(),reverse=True)]
@router.get("/destination-revenue")
def destination(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    rows=db.query(Destination.name,func.sum(Payment.amount)).join(TourPackage,TourPackage.destination_id==Destination.id).join(Booking,Booking.package_id==TourPackage.id).join(Payment,Payment.booking_id==Booking.id).filter(Payment.payment_status=="Success").group_by(Destination.id).all();return [{"destination":a,"revenue":float(b or 0)} for a,b in rows]
@router.get("/package-performance")
def package(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    rows=db.query(TourPackage.package_name,func.count(Booking.id),func.sum(Payment.amount)).outerjoin(Booking,Booking.package_id==TourPackage.id).outerjoin(Payment,Payment.booking_id==Booking.id,).group_by(TourPackage.id).all();return [{"package":a,"bookings":b,"revenue":float(c or 0)} for a,b,c in rows]
@router.get("/cancellations")
def cancellations(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):return db.query(Cancellation).order_by(Cancellation.cancellation_date.desc()).all()
@router.get("/hotel-occupancy")
def hotel_occupancy(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    from app.models.hotel import Room,HotelReservation
    total=db.query(Room).count(); reserved=db.query(HotelReservation).count()
    return {"total_rooms":total,"reservation_records":reserved,"occupancy_rate_percent":round((reserved/total*100),2) if total else 0}

@router.get("/guide-utilization")
def guide_utilization(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    from app.models.guide import Guide,PackageGuide
    total=db.query(Guide).count(); assigned=db.query(PackageGuide).count()
    return {"total_guides":total,"assigned_tours":assigned,"utilization_rate_percent":round((assigned/total*100),2) if total else 0}

@router.get("/customer/{customer_id}/booking-history")
def customer_history(customer_id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager","Booking Agent"))):return db.query(Booking).filter(Booking.customer_id==customer_id).order_by(Booking.booking_date.desc()).all()
