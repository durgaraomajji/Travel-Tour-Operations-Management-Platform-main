from app.repositories.base import Repository
from app.models.booking import Booking
class BookingRepository(Repository):
    def __init__(self,db): super().__init__(db,Booking)
    def by_customer(self,customer_id): return self.db.query(Booking).filter(Booking.customer_id==customer_id)
    def by_package(self,package_id): return self.db.query(Booking).filter(Booking.package_id==package_id)
