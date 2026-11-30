-- Схема и тестовые данные базы гостиницы.
-- Создать базу: sqlite3 hotel.db < schema.sql

CREATE TABLE guests (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT
);

CREATE TABLE bookings (
    id          INTEGER PRIMARY KEY,
    guest_id    INTEGER NOT NULL REFERENCES guests(id),
    price_cents INTEGER NOT NULL CHECK (price_cents >= 0),
    checkin     DATE NOT NULL,
    checkout    DATE NOT NULL CHECK (checkout > checkin)
);

INSERT INTO guests (id, name, city) VALUES
    (1, 'Anna', 'Belgrade'),
    (2, 'Boris', 'Moscow'),
    (3, 'Vera', 'Belgrade'),
    (4, 'Gleb', 'Moscow');

INSERT INTO bookings (id, guest_id, price_cents, checkin, checkout) VALUES
    (1, 1, 5000, '2012-11-10', '2012-11-20'),
    (2, 1, 8000, '2012-11-10', '2012-11-20'),
    (3, 3, 10000, '2013-02-05', '2013-02-20'),
    (4, 2, 3000, '2013-01-04', '2013-01-08');
