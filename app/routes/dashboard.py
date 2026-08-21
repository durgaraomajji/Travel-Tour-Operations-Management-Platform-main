from fastapi import APIRouter,Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.package import TourPackage
from app.models.booking import Booking
from app.models.payment import Payment
from app.models.destination import Destination
from app.models.review import Review
from app.models.hotel import HotelReservation
from app.models.guide import PackageGuide
from app.core.deps import roles
router=APIRouter(prefix="/dashboard",tags=["Dashboard & Analytics"])
@router.get("/summary")
def summary(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    return {"total_customers":db.query(User).filter(User.role=="Customer").count(),"total_packages":db.query(TourPackage).count(),"active_tours":db.query(TourPackage).filter(TourPackage.status=="Published").count(),"total_bookings":db.query(Booking).count(),"confirmed_bookings":db.query(Booking).filter(Booking.booking_status=="Confirmed").count(),"cancelled_bookings":db.query(Booking).filter(Booking.booking_status=="Cancelled").count(),"total_revenue":float(db.query(func.coalesce(func.sum(Payment.amount),0)).filter(Payment.payment_status=="Success").scalar() or 0),"total_refunds":float(db.query(func.coalesce(func.sum(Payment.amount),0)).filter(Payment.payment_status=="Refunded").scalar() or 0),"average_package_rating":float(db.query(func.coalesce(func.avg(Review.rating),0)).scalar() or 0),"hotel_reservations":db.query(HotelReservation).count(),"guide_assignments":db.query(PackageGuide).count()}
@router.get("/popular-destinations")
def popular(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    rows=db.query(Destination.name,func.count(Booking.id)).join(TourPackage,TourPackage.destination_id==Destination.id).join(Booking,Booking.package_id==TourPackage.id).group_by(Destination.id).order_by(func.count(Booking.id).desc()).all();return [{"destination":a,"bookings":b} for a,b in rows]
@router.get("/most-booked-packages")
def most(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    rows=db.query(TourPackage.package_name,func.count(Booking.id)).join(Booking,Booking.package_id==TourPackage.id).group_by(TourPackage.id).order_by(func.count(Booking.id).desc()).all();return [{"package":a,"bookings":b} for a,b in rows]
@router.get("/hotel-occupancy")
def occupancy(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):return {"reserved_room_records":db.query(HotelReservation).count()}
@router.get("/guide-utilization")
def guide_util(db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):return {"assigned_tours":db.query(PackageGuide).count()}
