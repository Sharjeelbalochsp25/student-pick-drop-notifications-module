# 🚍 Student Pick-and-Drop System – Notifications Module

## 📌 Overview

The **Notifications Module** is a backend REST API developed as part of the **Student Pick-and-Drop System** for SafeX Solutions.

Its purpose is to notify parents when a school vehicle is approaching the pickup or drop-off location. The API allows notifications to be created, viewed, updated, and deleted.

---

## 🚀 Features

- Create a notification
- View all notifications
- View a notification by ID
- Update notification status
- Delete a notification
- PostgreSQL database integration
- RESTful API
- Automated testing with Pytest

---

## 🛠 Technologies Used

- Python 3.14
- Flask
- PostgreSQL
- SQLAlchemy
- Flask-Migrate
- Pytest
- Git & GitHub

---

## 📁 Project Structure

```
Student Pick-and-Drop-System/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── notifications.py
│   └── routes.py
│
├── tests/
│   └── test_notifications.py
│
├── migrations/
├── run.py
├── requirements.txt
├── README.md
├── .env
└── pytest.ini
```

---

## 🗄 Database Schema

### Notification

| Field | Type |
|--------|------|
| id | Integer |
| student_name | String |
| parent_phone | String |
| vehicle_number | String |
| route | String |
| status | String |
| created_at | DateTime |

---

## 📡 API Endpoints

### Create Notification

```
POST /notifications/
```

### Get All Notifications

```
GET /notifications/all
```

### Get Notification by ID

```
GET /notifications/<id>
```

### Update Notification

```
PUT /notifications/<id>
```

### Delete Notification

```
DELETE /notifications/<id>
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/student_pick_drop
SECRET_KEY=your_secret_key
```

If your PostgreSQL password contains `@`, replace it with `%40`.

Example:

```
Talha@123
```

becomes

```
Talha%40123
```

---

## ▶️ Run the Project

```bash
python run.py
```

Server runs on:

```
http://127.0.0.1:5000
```

---

## 🧪 Run Tests

```bash
pytest
```

Expected output:

```
2 passed
```

---

## 📷 Sample API Testing

Use **Postman** to test:

- POST `/notifications/`
- GET `/notifications/all`
- GET `/notifications/1`
- PUT `/notifications/1`
- DELETE `/notifications/1`

---

## 👨‍💻 Author

**SHARJEEL**

Backend Developer (Intern)

SafeX Solutions Internship Program