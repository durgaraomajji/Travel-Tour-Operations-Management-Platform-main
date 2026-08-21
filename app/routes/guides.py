from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.guide import Guide,PackageGuide
from app.models.package import TourPackage
from app.schemas.common import GuideIn
from app.core.deps import roles
router=APIRouter(prefix="/guides",tags=["Guides"])
@router.post("")
def create(d:GuideIn,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    if db.query(Guide).filter(Guide.email==d.email).first():raise HTTPException(409,"Guide email exists")
    x=Guide(**d.model_dump());db.add(x);db.commit();db.refresh(x);return x
@router.get("")
def list_(db:Session=Depends(get_db)):return db.query(Guide).all()
@router.post("/packages/{package_id}/assign-guide/{guide_id}")
def assign(package_id:int,guide_id:int,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager"))):
    p=db.get(TourPackage,package_id);g=db.get(Guide,guide_id)
    if not p or not g:raise HTTPException(404,"Package or guide not found")
    if g.availability_status!="Available":raise HTTPException(400,"Inactive guide cannot be assigned")
    # overlapping tours: same guide cannot be assigned to packages whose date ranges overlap
    overlaps=db.query(PackageGuide).join(TourPackage,TourPackage.id==PackageGuide.package_id).filter(PackageGuide.guide_id==guide_id,TourPackage.start_date<p.end_date,TourPackage.end_date>p.start_date).first()
    if overlaps:raise HTTPException(409,"Guide has an overlapping tour assignment")
    x=PackageGuide(package_id=package_id,guide_id=guide_id);db.add(x);db.commit();return {"message":"Guide assigned"}
