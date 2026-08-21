from app.database import SessionLocal
from app.services.notification import notify

def notification_task(user_id,kind,message):
    db=SessionLocal()
    try:
        notify(db,user_id,kind,message);db.commit()
    finally: db.close()
