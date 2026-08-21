from pydantic import BaseModel,Field,EmailStr,model_validator
from typing import Optional
from datetime import date,time,datetime

class RegisterIn(BaseModel): name:str; email:EmailStr; phone:Optional[str]=None; address:Optional[str]=None; emergency_contact:Optional[str]=None; password:str=Field(min_length=8); role:str="Customer"
class TokenOut(BaseModel): access_token:str; refresh_token:str; token_type:str="bearer"
class PasswordChange(BaseModel): old_password:str; new_password:str=Field(min_length=8)
class DestinationIn(BaseModel): name:str; country:str; state:Optional[str]=None; description:Optional[str]=None; best_season:Optional[str]=None; status:str="Active"
class PackageIn(BaseModel):
    package_name:str; destination_id:int; description:Optional[str]=None; duration_days:int=Field(gt=0); base_price:float=Field(gt=0); max_capacity:int=Field(gt=0); available_slots:Optional[int]=None; start_date:date; end_date:date; status:str="Draft"
    @model_validator(mode="after")
    def valid(self):
        if self.end_date<=self.start_date: raise ValueError("end_date must be after start_date")
        if self.available_slots is not None and self.available_slots>self.max_capacity: raise ValueError("available_slots cannot exceed max_capacity")
        return self
class ItineraryIn(BaseModel):
    day_number:int=Field(gt=0)
    title:str
    description:Optional[str]=None
    location:Optional[str]=None
    start_time:Optional[time]=None
    end_time:Optional[time]=None
class CustomerIn(BaseModel): name:str; email:EmailStr; phone:Optional[str]=None; address:Optional[str]=None; emergency_contact:Optional[str]=None
class TravelerIn(BaseModel): full_name:str; date_of_birth:Optional[date]=None; gender:Optional[str]=None; passport_number:Optional[str]=None; nationality:Optional[str]=None; special_requirements:Optional[str]=None
class BookingIn(BaseModel): customer_id:int; package_id:int; number_of_travelers:int=Field(gt=0); discount:float=Field(default=0,ge=0); tax:Optional[float]=None
class CancelIn(BaseModel): reason:str=Field(min_length=1,max_length=500)
class HotelIn(BaseModel): hotel_name:str; destination_id:int; address:Optional[str]=None; rating:float=Field(default=0,ge=0,le=5); contact_number:Optional[str]=None
class RoomIn(BaseModel): hotel_id:int; room_type:str; room_number:str; price_per_night:float=Field(gt=0); capacity:int=Field(gt=0); availability_status:str="Available"
class ReservationIn(BaseModel): booking_id:int; room_id:int; check_in:date; check_out:date; number_of_rooms:int=Field(default=1,gt=0)
class ActivityIn(BaseModel): package_id:int; activity_name:str; location:Optional[str]=None; duration:Optional[str]=None; price:float=Field(default=0,ge=0); capacity:int=Field(gt=0)
class GuideIn(BaseModel): name:str; email:EmailStr; phone:Optional[str]=None; specialization:Optional[str]=None; availability_status:str="Available"
class PaymentIn(BaseModel): amount:float=Field(gt=0); payment_method:str; transaction_id:str
class ReviewIn(BaseModel): customer_id:int; package_id:int; booking_id:int; rating:int=Field(ge=1,le=5); review_text:Optional[str]=None

class ActivityReservationIn(BaseModel):
    booking_id:int
    quantity:int=Field(gt=0)
