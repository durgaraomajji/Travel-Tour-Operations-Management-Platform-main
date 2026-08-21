from app.repositories.base import Repository
from app.models.destination import Destination
class DestinationRepository(Repository):
    def __init__(self,db): super().__init__(db,Destination)
    def search(self,search=None,country=None,season=None):
        q=self.db.query(Destination).filter(Destination.is_deleted==False)
        if search:q=q.filter(Destination.name.ilike(f"%{search}%"))
        if country:q=q.filter(Destination.country.ilike(f"%{country}%"))
        if season:q=q.filter(Destination.best_season.ilike(f"%{season}%"))
        return q
