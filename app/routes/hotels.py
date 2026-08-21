from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.hotel import Hotel,Room,HotelReservation
from app.models.booking import Booking
from app.schemas.common import HotelIn,RoomIn,ReservationIn
from app.core.deps import current_user,roles
from app.services.notification import hotel_confirmation
router=APIRouter(prefix="/Hotels",tags=["Hotels"])
@router.post("/hotels")
def hotel(d:HotelIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=Hotel(**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("/hotels")
def hotels(db:Session=Depends(get_db)):return db.query(Hotel).all()
@router.post("/rooms")
def room(d:RoomIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    if not db.get(Hotel,d.hotel_id):raise HTTPException(404,"Hotel not found")
    x=Room(**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("/hotels/{hotel_id}/rooms")
def rooms(hotel_id:int,db:Session=Depends(get_db)):return db.query(Room).filter(Room.hotel_id==hotel_id).all()
@router.post("/hotel-reservations")
def reserve(d:ReservationIn,db:Session=Depends(get_db),u=Depends(current_user)):
    if d.check_out<=d.check_in:raise HTTPException(400,"Check-out must be after check-in")
    b=db.get(Booking,d.booking_id);r=db.get(Room,d.room_id)
    if not b or not r:raise HTTPException(404,"Booking or room not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    if b.number_of_travelers>r.capacity*d.number_of_rooms:raise HTTPException(400,"Room capacity does not support travelers")
    overlap=db.query(HotelReservation).filter(HotelReservation.room_id==r.id,HotelReservation.check_in<d.check_out,HotelReservation.check_out>d.check_in).first()
    if overlap:raise HTTPException(409,"Overlapping room reservation")
    nights=(d.check_out-d.check_in).days; total=r.price_per_night*nights*d.number_of_rooms
    x=HotelReservation(**d.model_dump(),total_amount=total);db.add(x);db.flush();hotel_confirmation(db,b.customer_id,x.id);db.commit();db.refresh(x);return x
@router.get("/hotel-reservations")
def reservations(db:Session=Depends(get_db),u=Depends(current_user)):
    q=db.query(HotelReservation).join(Booking,Booking.id==HotelReservation.booking_id)
    if u.role=="Customer":q=q.filter(Booking.customer_id==u.id)
    return q.all()
