from fastapi import BackgroundTasks
from app.services.background import notification_task

def queue_booking_confirmation(tasks:BackgroundTasks,user_id,booking_id):
    tasks.add_task(notification_task,user_id,"BOOKING_CONFIRMATION",f"Booking {booking_id} confirmed")
def queue_payment_success(tasks,user_id,booking_id):
    tasks.add_task(notification_task,user_id,"PAYMENT_SUCCESS",f"Payment for booking {booking_id} succeeded")
def queue_payment_failure(tasks,user_id,booking_id):
    tasks.add_task(notification_task,user_id,"PAYMENT_FAILURE",f"Payment for booking {booking_id} failed")
def queue_tour_cancellation(tasks,user_id,booking_id):
    tasks.add_task(notification_task,user_id,"TOUR_CANCELLATION",f"Booking {booking_id} was cancelled")
def queue_refund(tasks,user_id,booking_id,amount):
    tasks.add_task(notification_task,user_id,"REFUND_PROCESSING",f"Refund of {amount:.2f} processed for booking {booking_id}")
def queue_hotel(tasks,user_id,reservation_id):
    tasks.add_task(notification_task,user_id,"HOTEL_CONFIRMATION",f"Hotel reservation {reservation_id} confirmed")
def queue_upcoming_reminder(tasks,user_id,booking_id):
    tasks.add_task(notification_task,user_id,"UPCOMING_TOUR_REMINDER",f"Upcoming tour reminder for booking {booking_id}")
