from pydantic import BaseModel, ConfigDict

class BookingDates(BaseModel):
    model_config = ConfigDict(strict=True)
    checkin: str
    checkout: str

class Booking(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str
    lastname: str
    totalprice: int | float
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None