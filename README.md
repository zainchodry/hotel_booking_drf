
# 🏨 Hotel Room Booking API (Django REST Framework)

This is a **RESTful API** for a simple **hotel room booking system**, built using **Django** and **Django REST Framework (DRF)**.  
The system allows users to register, log in, browse room types, check availability, and book rooms.

---

## 🚀 Features

- **JWT Authentication**
- **User Registration & Login**
- **Room Types Management**
- **Room Listing & Details**
- **Room Reservations with overlapping date checks**
- **Room Availability Search**
- Modular structure (`accounts`, `rooms`, `reservations`, `availability` apps)

---

## 🏗 Project Structure

```
hotel_booking/
│
├── hotel_booking/             # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── accounts/                  # User management
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── rooms/                     # Room types and room management
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── reservations/              # Reservation system
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── availability/              # Room availability check
│   ├── views.py
│   ├── urls.py
│   └── serializers.py
│
└── manage.py
```

---

## 🛠 Installation

### 1. Clone the repository
```bash
git clone hotel_booking_drf.git
cd hotel_booking_drf
```

### 2. Create a virtual environment
```bash
python -m venv env
source env/bin/activate  # On Windows: .,\env\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> Create a `requirements.txt` file with the following dependencies:
```txt
Django>=4.2
djangorestframework
djangorestframework-simplejwt
```

### 4. Apply migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser
```bash
python manage.py createsuperuser
```

### 6. Run the server
```bash
python manage.py runserver
```

---

## 🔐 Authentication

This project uses **JWT authentication** via `djangorestframework-simplejwt`.

### Endpoints:

| Method | Endpoint                          | Description               |
|--------|-----------------------------------|---------------------------|
| POST   | `/api/accounts/register/`         | Create a new user         |
| POST   | `/api/accounts/login/`            | Get access & refresh token |
| POST   | `/api/accounts/token/refresh/`    | Refresh expired token     |

---

## 📋 API Endpoints Overview

### 🧑‍💼 Accounts

| Method | Endpoint                    | Description              |
|--------|-----------------------------|--------------------------|
| POST   | `/api/accounts/register/`   | Register a new user      |
| POST   | `/api/accounts/login/`      | Login and obtain tokens  |

---

### 🏠 Rooms

| Method | Endpoint                    | Description              |
|--------|-----------------------------|--------------------------|
| GET/POST  | `/api/rooms/room-types/`     | List / create room types |
| GET/PUT/DELETE | `/api/rooms/room-types/<id>/` | Retrieve / edit / delete room type |
| GET/POST  | `/api/rooms/rooms/`          | List / create rooms      |
| GET/PUT/DELETE | `/api/rooms/rooms/<id>/`    | Retrieve / edit / delete room |

---

### 📅 Reservations

| Method | Endpoint                    | Description                 |
|--------|-----------------------------|-----------------------------|
| GET/POST  | `/api/reservations/`        | List / create reservations  |
| GET/DELETE | `/api/reservations/<id>/`  | Retrieve / delete reservation |

---

### 🔍 Availability Check

| Method | Endpoint                    | Description                     |
|--------|-----------------------------|---------------------------------|
| GET    | `/api/availability/check/?check_in=YYYY-MM-DD&check_out=YYYY-MM-DD&room_type=ID` | Check available rooms for dates |

---

## 🛎 How Booking Works

- A user can book a room through `/api/reservations/` by sending:
```json
{
  "room_id": 1,
  "check_in": "2025-12-20",
  "check_out": "2025-12-25"
}
```
- The system will check for **overlapping reservations** and allow the booking only if the room is free.
- Users can only see and manage **their own reservations**.

---

## 🧪 Example Request (Booking a Room)

```bash
curl -X POST http://127.0.0.1:8000/api/reservations/   -H "Authorization: Bearer <TOKEN>"   -H "Content-Type: application/json"   -d '{
      "room_id": 2,
      "check_in": "2025-01-05",
      "check_out": "2025-01-08"
  }'
```

---

## 🧑‍💻 Tech Stack

- **Django** – Web framework
- **Django REST Framework** – API framework
- **SimpleJWT** – JWT Authentication
- **SQLite** (default) – Database

---

## 📌 Future Enhancements

- Payment Integration (Stripe, PayPal)
- Review & Rating System
- Admin Dashboard for insights
- Email Notifications for booking confirmation

---

## 📝 License

This project is licensed under the MIT License.