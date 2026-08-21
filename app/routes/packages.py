from fastapi import APIRouter,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.package import TourPackage
from app.models.review import Review
from app.models.destination import Destination
from app.schemas.common import PackageIn
from app.core.deps import roles
router=APIRouter(prefix="/packages",tags=["Packages"])
@router.post("")
def create(d:PackageIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    if not db.get(Destination,d.destination_id):raise HTTPException(404,"Destination not found")
    slots=d.available_slots if d.available_slots is not None else d.max_capacity
    x=TourPackage(**d.model_dump(exclude={"available_slots"}),available_slots=slots);db.add(x);db.commit();db.refresh(x);return x
@router.get("")
def list_(destination_id=None,min_price=None,max_price=None,min_duration=None,max_duration=None,available_only:bool=False,date_from=None,date_to=None,status=None,search=None,min_rating:float|None=None,page:int=Query(1,ge=1),limit:int=Query(10,ge=1,le=100),sort_by:str="start_date",sort_order:str="asc",db:Session=Depends(get_db)):
    q=db.query(TourPackage).filter(TourPackage.is_deleted==False)
    if destination_id:q=q.filter(TourPackage.destination_id==destination_id)
    if min_price is not None:q=q.filter(TourPackage.base_price>=float(min_price))
    if max_price is not None:q=q.filter(TourPackage.base_price<=float(max_price))
    if min_duration is not None:q=q.filter(TourPackage.duration_days>=int(min_duration))
    if max_duration is not None:q=q.filter(TourPackage.duration_days<=int(max_duration))
    if available_only:q=q.filter(TourPackage.available_slots>0,TourPackage.status=="Published")
    if date_from:q=q.filter(TourPackage.start_date>=date_from)
    if date_to:q=q.filter(TourPackage.end_date<=date_to)
    if status:q=q.filter(TourPackage.status==status)
    if search:q=q.filter(TourPackage.package_name.ilike(f"%{search}%"))
    if min_rating is not None:q=q.outerjoin(Review,Review.package_id==TourPackage.id).group_by(TourPackage.id).having(func.coalesce(func.avg(Review.rating),0)>=float(min_rating))
    col=getattr(TourPackage,sort_by,None) or TourPackage.start_date
    q=q.order_by(col.desc() if sort_order.lower()=="desc" else col.asc())
    return q.offset((page-1)*limit).limit(limit).all()
@router.get("/{id}")
def get(id:int,db:Session=Depends(get_db)):
    x=db.get(TourPackage,id)
    if not x or x.is_deleted:raise HTTPException(404,"Package not found")
    return x
@router.put("/{id}")
def update(id:int,d:PackageIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=db.get(TourPackage,id)
    if not x:raise HTTPException(404,"Package not found")
    slots=d.available_slots if d.available_slots is not None else x.available_slots
    if slots>d.max_capacity:raise HTTPException(400,"Available slots cannot exceed capacity")
    for k,v in d.model_dump(exclude={"available_slots"}).items():setattr(x,k,v)
    x.available_slots=slots;db.commit();db.refresh(x);return x
@router.delete("/{id}")
def delete(id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=db.get(TourPackage,id)
    if not x:raise HTTPException(404,"Package not found")
    x.status="Cancelled";x.is_deleted=True;from datetime import datetime;x.deleted_at=datetime.utcnow();db.commit();return {"message":"Package cancelled and soft-deleted"}
