# Trekking Management Application (TMA) - V2

## Project Overview

The Trekking Management Application (TMA) is a full-stack web application developed as part of the Modern Application Development II (MAD-II) course. The application helps manage trekking activities by providing separate dashboards and functionalities for Admin, Trek Staff, and Trekkers.

The system allows users to register, browse available treks, book trekking events, and view their trekking history. Administrators can manage treks, staff, bookings, and users, while trek staff can manage only their assigned treks.

---

## Technologies Used

### Backend
- Flask
- Flask SQLAlchemy
- Flask CORS
- SQLite
- Redis
- Celery
- Flask-Mail

### Frontend
- Vue.js 3
- Vue Router
- Axios
- Bootstrap 5

---

## Features

### Admin
- Secure login
- Dashboard
- Add/Edit/Delete Treks
- Add Trek Staff
- Assign Staff to Treks
- View Users
- View Bookings
- Search Users, Staff and Treks

### Trek Staff
- Login
- View Assigned Treks
- Update Trek Status
- Update Available Slots
- View Registered Participants
- Mark Trek Completed

### Trekker
- Register/Login
- Browse Treks
- Search Treks
- Book Treks
- View Booking History
- Update Profile
- Export Booking History (CSV)

### Background Jobs
- Daily Trek Reminder Emails
- Monthly Admin Activity Report
- CSV Export using Celery

### Performance
- Redis Caching
- API Optimization

---

## Project Structure

```
trek_mad2/
│
├── app.py
├── models.py
├── config.py
├── requirements.txt
├── seed_admin.py
├── tasks.py
├── celery_worker.py
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── views/
│   └── router/
│
├── templates/
├── static/
└── instance/
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd trek_mad2
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Redis

```bash
redis-server
```

---

## Run Celery Worker

```bash
celery -A app.celery worker -P solo -l info
```

---

## Run Celery Beat

```bash
celery -A app.celery beat -l info
```

---

## Run Flask Backend

```bash
python app.py
```

---

## Run Vue Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## Default Admin Login

```
Email:
admin@gmail.com

Password:
admin123
```

(Change according to your project.)

---

## Developed For

Modern Application Development II (MAD-II)
