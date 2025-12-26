import aiosqlite
from datetime import datetime
from typing import List, Optional

DATABASE_NAME = "rental.db"

async def init_db():
    """Инициализация базы данных"""
    async with aiosqlite.connect(DATABASE_NAME) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_type TEXT NOT NULL,
                client_name TEXT NOT NULL,
                client_phone TEXT NOT NULL,
                rental_date DATE NOT NULL,
                rental_time TIME NOT NULL,
                duration_hours INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

async def get_all_bookings() -> List[dict]:
    """Получить все заявки"""
    async with aiosqlite.connect(DATABASE_NAME) as db:
        db. row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM bookings ORDER BY rental_date, rental_time"
        ) as cursor:
            rows = await cursor.fetchall()
            return [dict(row) for row in rows]

async def create_booking(
    vehicle_type: str,
    client_name: str,
    client_phone: str,
    rental_date: str,
    rental_time: str,
    duration_hours: int
) -> int:
    """Создать новую заявку"""
    async with aiosqlite.connect(DATABASE_NAME) as db:
        cursor = await db.execute(
            """
            INSERT INTO bookings (vehicle_type, client_name, client_phone, rental_date, rental_time, duration_hours)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (vehicle_type, client_name, client_phone, rental_date, rental_time, duration_hours)
        )
        await db.commit()
        return cursor.lastrowid

async def delete_booking(booking_id: int) -> bool:
    """Удалить заявку"""
    async with aiosqlite. connect(DATABASE_NAME) as db:
        await db.execute("DELETE FROM bookings WHERE id = ? ", (booking_id,))
        await db.commit()
        return True

async def update_booking_date(booking_id: int, new_date: str, new_time: str) -> bool:
    """Перенести заявку на другую дату"""
    async with aiosqlite.connect(DATABASE_NAME) as db:
        await db.execute(
            "UPDATE bookings SET rental_date = ?, rental_time = ? WHERE id = ?",
            (new_date, new_time, booking_id)
        )
        await db.commit()
        return True