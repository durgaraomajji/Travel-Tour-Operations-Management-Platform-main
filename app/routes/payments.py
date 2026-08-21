from fastapi import APIRouter,Depends,HTTPException,BackgroundTasks
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.payment import Payment
from app.models.booking import Booking
from app.schemas.common import PaymentIn
from app.core.deps import current_user,roles
from app.services.booking import confirm
from app.services.notification import payment_success,refund_processing
from app.services.notifications_background import queue_payment_success,queue_refund
from app.services.background import notification_task
router=APIRouter(prefix="/payments",tags=["Payments"])
METHODS={"UPI","Card","Net Banking","Wallet"}
@router.post("/{booking_id}")
def pay(booking_id:int,d:PaymentIn,background_tasks:BackgroundTasks,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,booking_id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    if d.payment_method not in METHODS:raise HTTPException(400,"Invalid payment method")
    if d.amount>b.total_amount:raise HTTPException(400,"Payment cannot exceed booking amount")
    if db.query(Payment).filter(Payment.transaction_id==d.transaction_id).first():raise HTTPException(409,"Duplicate transaction")
    paid=sum(x.amount for x in db.query(Payment).filter(Payment.booking_id==b.id,Payment.payment_status=="Success").all())
    if paid+d.amount>b.total_amount:raise HTTPException(400,"Cumulative payment exceeds booking amount")
    x=Payment(booking_id=booking_id,amount=d.amount,payment_method=d.payment_method,transaction_id=d.transaction_id,payment_status="Success");db.add(x);db.flush();payment_success(db,b.customer_id,b.id)
    if round(paid+d.amount,2)>=round(b.total_amount,2):confirm(db,b,u.id)
    db.commit(); background_tasks.add_task(notification_task,b.customer_id,"PAYMENT_SUCCESS",f"Payment for booking {b.id} succeeded");db.refresh(x);return x
@router.post("/{booking_id}/failure")
def fail(booking_id:int,d:PaymentIn,background_tasks:BackgroundTasks,db:Session=Depends(get_db),u=Depends(current_user)):
    b=db.get(Booking,booking_id)
    if not b:raise HTTPException(404,"Booking not found")
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    if db.query(Payment).filter(Payment.transaction_id==d.transaction_id).first():raise HTTPException(409,"Duplicate transaction")
    x=Payment(booking_id=booking_id,amount=d.amount,payment_method=d.payment_method,transaction_id=d.transaction_id,payment_status="Failed");db.add(x);db.commit();background_tasks.add_task(notification_task,b.customer_id,"PAYMENT_FAILURE",f"Payment for booking {b.id} failed");db.refresh(x);return x

@router.get("")
def list_(db:Session=Depends(get_db),u=Depends(current_user)):return db.query(Payment).all()
@router.get("/{payment_id}")
def get(payment_id:int,db:Session=Depends(get_db),u=Depends(current_user)):
    x=db.get(Payment,payment_id)
    if not x:raise HTTPException(404,"Payment not found")
    b=db.get(Booking,x.booking_id)
    if u.role=="Customer" and b.customer_id!=u.id:raise HTTPException(403,"Access denied")
    return x
@router.post("/{payment_id}/refund")
def refund(payment_id:int,background_tasks:BackgroundTasks,db:Session=Depends(get_db),u=Depends(roles("Super Admin","Tour Manager","Booking Agent"))):
    x=db.get(Payment,payment_id)
    if not x:raise HTTPException(404,"Payment not found")
    if x.payment_status!="Success":raise HTTPException(400,"Only successful payment can be refunded")
    x.payment_status="Refunded";b=db.get(Booking,x.booking_id);refund_processing(db,b.customer_id,b.id,x.amount);db.commit();background_tasks.add_task(notification_task,b.customer_id,"REFUND_PROCESSING",f"Refund of {x.amount:.2f} processed for booking {b.id}");return {"message":"Refund processed","amount":x.amount}
