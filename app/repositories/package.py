from app.repositories.base import Repository
from app.models.package import TourPackage
class PackageRepository(Repository):
    def __init__(self,db): super().__init__(db,TourPackage)
    def available(self): return self.db.query(TourPackage).filter(TourPackage.is_deleted==False,TourPackage.available_slots>0,TourPackage.status=="Published")
