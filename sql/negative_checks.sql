-- Проверки ограничений таблицы bookings.
-- Каждая команда должна завершиться ошибкой.

PRAGMA foreign_keys = ON;

-- Гость с id 99 не существует: ожидается FOREIGN KEY constraint failed
INSERT INTO bookings (id, guest_id, price_cents, checkin, checkout) VALUES 
	(5, 99, 6600, '2012-12-12', '2012-12-13');

-- Отрицательная цена: ожидается CHECK constraint failed: price_cents >= 0
INSERT INTO bookings (id, guest_id, price_cents, checkin, checkout) VALUES 
	(6, 2, -6600, '2012-12-12', '2012-12-13');

-- Выезд раньше заезда: ожидается CHECK constraint failed: checkout > checkin
INSERT INTO bookings (id, guest_id, price_cents, checkin, checkout) VALUES 
	(7, 3, 6600, '2012-12-13', '2012-12-12');