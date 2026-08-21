from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.review import Review
from app.models.booking import Booking
from app.schemas.common import ReviewIn
from app.core.deps import current_user
router=APIRouter(prefix="/reviews",tags=["Reviews"])
@router.post("")
def create(d:ReviewIn,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,d.booking_id)
    if u.role!="Customer" or not b or b.customer_id!=u.id or b.package_id!=d.package_id or b.booking_status!="Completed":raise HTTPException(400,"Only customers with completed bookings can review")
    if db.query(Review).filter(Review.booking_id==d.booking_id).first():raise HTTPException(409,"One review per booking")
    x=Review(**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("/packages/{package_id}")
def list_(package_id:int,db:Session=Depends(get_db)):return db.query(Review).filter(Review.package_id==package_id).all()
@router.put("/{review_id}")
def update(review_id:int,d:ReviewIn,db:Session=Depends(get_db),u=Depends(current_user)):
    x=db.get(Review,review_id)
    if not x:raise HTTPException(404,"Review not found")
    if x.customer_id!=u.id:raise HTTPException(403,"Access denied")
    x.rating=d.rating;x.review_text=d.review_text;db.commit();db.refresh(x);return x
@router.delete("/{review_id}")
def delete(review_id:int,db:Session=Depends(get_db),u=Depends(current_user)):
    x=db.get(Review,review_id)
    if not x:raise HTTPException(404,"Review not found")
    if x.customer_id!=u.id and u.role!="Super Admin":raise HTTPException(403,"Access denied")
    db.delete(x);db.commit();return {"message":"Review deleted"}
