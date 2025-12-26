from fastapi import FastAPI, HTTPException, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
import uvicorn

from database import init_db, get_all_bookings, create_booking, delete_booking, update_booking_date

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Инициализация при запуске
    await init_db()
    yield
    # Cleanup при остановке (если нужно)

app = FastAPI(
    title="Rental Service API",
    description="Сервис аренды автомобилей, вертолётов и яхт",
    version="1.0.0",
    lifespan=lifespan
)

# Подключаем статические файлы и шаблоны
app. mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# HTML интерфейс
@app. get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Главная страница с интерфейсом"""
    bookings = await get_all_bookings()
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "bookings":  bookings}
    )

# API endpoints
@app.get("/api/bookings")
async def api_get_bookings():
    """Получить все заявки"""
    bookings = await get_all_bookings()
    return bookings

@app.post("/api/bookings")
async def api_create_booking(
    vehicle_type: str = Form(...),
    client_name: str = Form(...),
    client_phone: str = Form(...),
    rental_date: str = Form(...),
    rental_time: str = Form(...),
    duration_hours: int = Form(...)
):
    """Создать новую заявку"""
    try:
        booking_id = await create_booking(
            vehicle_type=vehicle_type,
            client_name=client_name,
            client_phone=client_phone,
            rental_date=rental_date,
            rental_time=rental_time,
            duration_hours=duration_hours
        )
        return RedirectResponse(url="/", status_code=303)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/bookings/{booking_id}/delete")
async def api_delete_booking(booking_id: int):
    """Удалить заявку"""
    try:
        await delete_booking(booking_id)
        return RedirectResponse(url="/", status_code=303)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/bookings/{booking_id}/update")
async def api_update_booking(
    booking_id: int,
    rental_date: str = Form(...),
    rental_time: str = Form(...)
):
    """Перенести заявку на другую дату"""
    try:
        await update_booking_date(
            booking_id=booking_id,
            new_date=rental_date,
            new_time=rental_time
        )
        return RedirectResponse(url="/", status_code=303)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)