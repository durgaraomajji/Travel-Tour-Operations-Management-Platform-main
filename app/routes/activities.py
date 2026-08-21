from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.activity import Activity,ActivityReservation
from app.models.package import TourPackage
from app.schemas.common import ActivityIn,ActivityReservationIn
from app.core.deps import roles,current_user
router=APIRouter(prefix="/activities",tags=["Activities"])
@router.post("")
def create(d:ActivityIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    if not db.get(TourPackage,d.package_id):raise HTTPException(404,"Package not found")
    x=Activity(**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("")
def list_(package_id=None,db:Session=Depends(get_db)):
    q=db.query(Activity)
    if package_id:q=q.filter(Activity.package_id==package_id)
    return q.all()

@router.post("/{activity_id}/reserve")
def reserve(activity_id:int,d:ActivityReservationIn,db:Session=Depends(get_db),u=Depends(current_user)):
    a=db.get(Activity,activity_id)
    if not a:raise HTTPException(404,"Activity not found")
    from app.models.booking import Booking
    b=db.get(Booking,d.booking_id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    used=sum(x.quantity for x in db.query(ActivityReservation).filter(ActivityReservation.activity_id==activity_id).all())
    if used+d.quantity>a.capacity:raise HTTPException(400,"Activity capacity exceeded")
    x=ActivityReservation(activity_id=activity_id,booking_id=d.booking_id,quantity=d.quantity);db.add(x);db.commit();db.refresh(x);return x
