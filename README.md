# 🍽️ Lazzat Restoran — O'rnatish Yo'riqnomasi

## Talablar
- Python 3.8+ (3.14 ham ishlaydi)
- pip

---

## ⚡ Tez Ishga Tushirish (5 qadam)

```bash
# 1. Virtual muhit
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 2. Django o'rnatish
pip install django pillow

# 3. MA'LUMOTLAR BAZASI — MUHIM: avval eski db.sqlite3 ni o'chiring!
del db.sqlite3                 # Windows
python manage.py migrate

# 4. Boshlang'ich ma'lumotlar (25 stol + 12 taom)
python seed_data.py

# 5. Superuser yaratish
python manage.py createsuperuser

# 6. Server
python manage.py runserver
```

Sayt: http://127.0.0.1:8000/auth/
Admin: http://127.0.0.1:8000/admin/

---

## ⚠️ MUHIM: Eski db.sqlite3 bor bo'lsa

Eski bazani o'chirmay migrate qilsangiz xato chiqadi!

```bash
# Windows
del db.sqlite3
python manage.py migrate

# Mac/Linux
rm db.sqlite3
python manage.py migrate
```

---

## 📁 Fayl Tuzilmasi

```
restaurant/
├── manage.py
├── seed_data.py
├── restaurant_project/
│   ├── settings.py
│   └── urls.py
└── restaurant_app/
    ├── models.py          ← CustomUser, Food, Table, Reservation
    ├── views.py
    ├── urls.py
    ├── forms.py
    ├── admin.py           ← To'liq ishlaydigan admin
    ├── migrations/
    │   └── 0001_initial.py
    └── templates/
        └── restaurant_app/
            ├── auth.html
            ├── base.html
            ├── home.html
            ├── about.html
            ├── menu.html
            └── reservation.html
```

---

## 🌐 Sahifalar

| Sahifa | URL |
|--------|-----|
| Login/Register | /auth/ |
| Bosh sahifa | / |
| Haqimizda | /about/ |
| Menyu | /menu/ |
| Bron qilish | /reservation/<id>/ |
| Admin panel | /admin/ |
