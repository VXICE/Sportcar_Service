from pydantic import BaseModel, Field
from datetime import date, time

class BookingCreate(BaseModel):
    vehicle_type: str = Field(..., description="Тип транспорта:  car, helicopter, yacht")
    client_name: str = Field(... , min_length=2, max_length=100)
    client_phone: str = Field(..., min_length=10, max_length=20)
    rental_date: str = Field(..., description="Дата в формате YYYY-MM-DD")
    rental_time: str = Field(..., description="Время в формате HH:MM")
    duration_hours: int = Field(..., ge=1, le=720)

class BookingUpdate(BaseModel):
    rental_date: str = Field(..., description="Новая дата в формате YYYY-MM-DD")
    rental_time: str = Field(..., description="Новое время в формате HH:MM")

class BookingResponse(BaseModel):
    id: int
    vehicle_type: str
    client_name: str
    client_phone:  str
    rental_date: str
    rental_time: str
    duration_hours: int
    created_at: str