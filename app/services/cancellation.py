from datetime import date
from app.models.cancellation import Cancellation

def refund_policy(days):
    if days>=15:return 90.0
    if days>=7:return 70.0
    if days>=2:return 40.0
    return 0.0

def calculate(package,booking):
    days=(package.start_date-date.today()).days
    pct=refund_policy(days)
    return pct,round(booking.total_amount*pct/100,2)

def record(db,booking,package,reason):
    pct,amount=calculate(package,booking)
    c=Cancellation(booking_id=booking.id,reason=reason,refund_percent=pct,refund_amount=amount)
    db.add(c); return c
