import sqlite3
from pathlib import Path

# __file__ — это переменная, которую Python создаёт сам в каждом файле .py. 
# Объявлять её не нужно. В ней лежит путь к тому файлу, в котором написан этот код.


#Позитивные:
#test_guests_from_belgrade: запрос 1 возвращает Anna и Vera;
def test_guests_from_belgrade(db):
    rows = db.execute('SELECT name FROM guests where city = "Belgrade"').fetchall()
    assert rows == [('Anna',), ('Vera',)]

#test_guests_without_bookings: запрос 7 возвращает только Gleb;
def test_guests_without_bookings(db):
    rows = db.execute("SELECT g.name FROM guests g left join bookings b on g.id = b.guest_id where b.id is NULL").fetchall()
    assert rows == [('Gleb',)]

