import pytest
from fastapi.testclient import TestClient
from main import app
import os

client = TestClient(app)


def test_main_page_loads():
    response = client.get("/")

    assert response.status_code == 200
    assert "Сервис аренды" in response.text
    assert "Добавить новую заявку" in response.text


def test_create_booking():
    if os.path.exists("rental. db"):
        os.remove("rental.db")

    booking_data = {
        "vehicle_type": "car",
        "client_name": "Иван Тестов",
        "client_phone": "+7 (999) 123-45-67",
        "rental_date": "2025-12-30",
        "rental_time": "14:00",
        "duration_hours": 3
    }

    response = client.post("/api/bookings", data=booking_data)

    assert response.status_code == 200

    response = client.get("/")
    assert "Иван Тестов" in response.text
    assert "+7 (999) 123-45-67" in response.text