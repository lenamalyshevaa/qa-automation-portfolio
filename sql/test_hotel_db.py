import sqlite3
from pathlib import Path
import pytest

# __file__ — это переменная, которую Python создаёт сам в каждом файле .py. 
# Объявлять её не нужно. В ней лежит путь к тому файлу, в котором написан этот код.


#Позитивные:
#test_guests_from_belgrade: запрос 1 возвращает Anna и Vera;
def test_guests_from_belgrade(db):
    rows = db.execute("SELECT name FROM guests where city = 'Belgrade' ORDER BY name").fetchall()
    assert rows == [('Anna',), ('Vera',)]

#test_guests_without_bookings: запрос 7 возвращает только Gleb;
def test_guests_without_bookings(db):
    rows = db.execute("SELECT g.name FROM guests g left join bookings b on g.id = b.guest_id where b.id is NULL").fetchall()
    assert rows == [('Gleb',)]

#test_total_price: сумма в центах 26000.
def test_total_price(db):
    total = db.execute("SELECT sum(price_cents) from bookings").fetchone()[0]
    assert total == 26000

#Негативные, через pytest.raises(sqlite3.IntegrityError):
@pytest.mark.parametrize(
    "guest_id, price_cents, checkin, checkout, error",
    [
        (99, 5000, "2026-01-01", "2026-01-05", "FOREIGN KEY"),
        (1, -100, "2026-01-01", "2026-01-05", "price_cents >= 0"),
        (1, 5000, "2026-01-05", "2026-01-01", "checkout > checkin"),
    ],
    ids=["unknown_guest", "negative_price", "checkout_before_checkin"],
)
def test_invalid_booking(db, guest_id, price_cents, checkin, checkout, error):
    with pytest.raises(sqlite3.IntegrityError, match=error):
        db.execute(
            "INSERT INTO bookings(guest_id, price_cents, checkin, checkout) VALUES (?, ?, ?, ?)",
            (guest_id, price_cents, checkin, checkout),
        )
