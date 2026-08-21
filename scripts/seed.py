from app.database import SessionLocal,Base,engine
from app.models import *
from app.core.security import hash_password
from datetime import date,timedelta
Base.metadata.create_all(bind=engine)
db=SessionLocal()
try:
    admin=db.query(User).filter(User.email=="admin@travel.com").first()
    if not admin:
        admin=User(name="Super Admin",email="admin@travel.com",password_hash=hash_password("Admin@12345"),role="Super Admin");db.add(admin)
    dest=Destination(name="Goa",country="India",state="Goa",description="Beach destination",best_season="Winter",status="Active")
    db.add(dest);db.flush()
    pkg=TourPackage(package_name="Goa Explorer",destination_id=dest.id,description="5 day Goa tour",duration_days=5,base_price=25000,max_capacity=20,available_slots=20,start_date=date.today()+timedelta(days=30),end_date=date.today()+timedelta(days=35),status="Published")
    db.add(pkg);db.commit();print("Seed complete. Admin: admin@travel.com / Admin@12345")
finally: db.close()
