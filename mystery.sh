#!/bin/bash
# Контрольная фазы «Linux, сеть, Docker».
# Отправляет на сервис 10 запросов и ничего не печатает.
# Что произошло, нужно выяснить по логам сервиса или по трафику.
# Запуск: ./mystery.sh            (локальный сервер в виртуалке)
#         ./mystery.sh http://адрес:порт

URL="${1:-http://192.168.64.2:3001}"
J="Content-Type: application/json"

curl -s -o /dev/null "$URL/ping"
curl -s -o /dev/null "$URL/booking"
curl -s -o /dev/null "$URL/booking/2"
curl -s -o /dev/null -X POST "$URL/booking" -H "$J" \
  -d '{"firstname":"Anna","lastname":"Ivanova","totalprice":120,"depositpaid":true,"bookingdates":{"checkin":"2026-12-20","checkout":"2026-12-25"},"additionalneeds":"Breakfast"}'
curl -s -o /dev/null "$URL/booking/999999"
curl -s -o /dev/null -X POST "$URL/booking" -H "$J" \
  -d '{"firstname":"Boris","lastname":'
curl -s -o /dev/null -X DELETE "$URL/booking/3"
curl -s -o /dev/null "$URL/bookings"
curl -s -o /dev/null -X POST "$URL/auth" -H "$J" \
  -d '{"username":"admin","password":"wrong"}'
curl -s -o /dev/null -X PATCH "$URL/booking/4" -H "$J" \
  -d '{"firstname":"Gleb"}'
