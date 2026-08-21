from fastapi import APIRouter,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.destination import Destination
from app.schemas.common import DestinationIn
from app.core.deps import current_user,roles
router=APIRouter(prefix="/destinations",tags=["Destinations"])
@router.post("")
def create(d:DestinationIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=Destination(**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("")
def list_(country=None,season=None,search=None,page:int=Query(1,ge=1),limit:int=Query(10,ge=1,le=100),db:Session=Depends(get_db)):
    q=db.query(Destination).filter(Destination.is_deleted==False)
    if country:q=q.filter(Destination.country.ilike(f"%{country}%"))
    if season:q=q.filter(Destination.best_season.ilike(f"%{season}%"))
    if search:q=q.filter(Destination.name.ilike(f"%{search}%"))
    return q.offset((page-1)*limit).limit(limit).all()
@router.get("/{id}")
def get(id:int,db:Session=Depends(get_db)):
    x=db.get(Destination,id)
    if not x or x.is_deleted:raise HTTPException(404,"Destination not found")
    return x
@router.put("/{id}")
def update(id:int,d:DestinationIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    x=db.get(Destination,id)
    if not x or x.is_deleted:raise HTTPException(404,"Destination not found")
    for k,v in d.model_dump().items():setattr(x,k,v)
    db.commit();db.refresh(x);return x
@router.delete("/{id}")
def delete(id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin"))):
    x=db.get(Destination,id)
    if not x:raise HTTPException(404,"Destination not found")
    from datetime import datetime
    x.is_deleted=True;x.deleted_at=datetime.utcnow();db.commit();return {"message":"Destination soft-deleted"}
