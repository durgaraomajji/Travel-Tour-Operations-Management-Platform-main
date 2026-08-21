from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.itinerary import Itinerary
from app.models.package import TourPackage
from app.schemas.common import ItineraryIn
from app.core.deps import roles
router=APIRouter(prefix="/Itinerary",tags=["Itinerary"])
def validate_time(d):
    if d.start_time and d.end_time and d.end_time<=d.start_time:raise HTTPException(400,"end_time must be after start_time")
@router.post("/packages/{package_id}/itinerary")
def create(package_id:int,d:ItineraryIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    p=db.get(TourPackage,package_id)
    if not p:raise HTTPException(404,"Package not found")
    if d.day_number>p.duration_days:raise HTTPException(400,"Itinerary day exceeds package duration")
    validate_time(d)
    if db.query(Itinerary).filter(Itinerary.package_id==package_id,Itinerary.day_number==d.day_number).first():raise HTTPException(409,"Day number already exists")
    x=Itinerary(package_id=package_id,**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("/packages/{package_id}/itinerary")
def list_(package_id:int,db:Session=Depends(get_db)):return db.query(Itinerary).filter(Itinerary.package_id==package_id).order_by(Itinerary.day_number).all()
@router.put("/itinerary/{id}")
def update(id:int,d:ItineraryIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=db.get(Itinerary,id)
    if not x:raise HTTPException(404,"Itinerary not found")
    p=db.get(TourPackage,x.package_id)
    if d.day_number>p.duration_days:raise HTTPException(400,"Itinerary day exceeds package duration")
    validate_time(d)
    for k,v in d.model_dump().items():setattr(x,k,v)
    db.commit();db.refresh(x);return x
@router.delete("/itinerary/{id}")
def delete(id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=db.get(Itinerary,id)
    if not x:raise HTTPException(404,"Itinerary not found")
    db.delete(x);db.commit();return {"message":"Itinerary deleted"}
