import requests, datetime as dt

API="http://127.0.0.1:8000/api/complaint"

samples = [
    ("Маршрут 12, опоздал в 08:30 на Орынбор көшесі. Автобус переполнен.", "2025-11-04T06:00:00Z"),
    ("Driver on route 32 drove dangerously near Respublika ave at 19:10", "2025-11-03T16:00:00Z"),
    ("Банк карта өтпеді, валидатор істемейді №5 бағытта.", "2025-11-02T10:00:00Z"),
    ("Маршрут 5 не остановился на Тауелсыздык, утром 07:50.", "2025-11-01T07:00:00Z"),
]

for text, ts in samples:
    r = requests.post(API, json={"received_at": ts, "text": text})
    print(r.status_code, r.json())
