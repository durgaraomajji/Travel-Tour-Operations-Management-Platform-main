from app.models.notification import Notification
def notify(db,user_id,kind,message):
    db.add(Notification(user_id=user_id,notification_type=kind,message=message))

def booking_confirmation(db,user_id,booking_id): notify(db,user_id,"BOOKING_CONFIRMATION",f"Booking {booking_id} confirmed")
def payment_success(db,user_id,booking_id): notify(db,user_id,"PAYMENT_SUCCESS",f"Payment for booking {booking_id} succeeded")
def payment_failure(db,user_id,booking_id): notify(db,user_id,"PAYMENT_FAILURE",f"Payment for booking {booking_id} failed")
def tour_cancellation(db,user_id,booking_id): notify(db,user_id,"TOUR_CANCELLATION",f"Booking {booking_id} was cancelled")
def refund_processing(db,user_id,booking_id,amount): notify(db,user_id,"REFUND_PROCESSING",f"Refund of {amount:.2f} processed for booking {booking_id}")
def hotel_confirmation(db,user_id,reservation_id): notify(db,user_id,"HOTEL_CONFIRMATION",f"Hotel reservation {reservation_id} confirmed")
