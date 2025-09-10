# **Evently - Mini Event Management System** 

## 📌 Overview
Evently is a full-stack Event Management System built using **FastAPI** (backend) and **Next.js + Shadcn UI** (frontend).  
Users can:
- Create events
- View upcoming events
- Manage attendees (bonus: pagination support)

---

## ⚙️ Tech Stack
- **Backend:** FastAPI, SQLAlchemy, Alembic, PostgreSQL (or SQLite)
- **Frontend:** Next.js, Shadcn UI
- **Database:** SQLite (default) / PostgreSQL
- **Testing:** Pytest
- **Deployment:** Uvicorn (backend), Vercel (frontend optional)

---

## 🚀 Setup Instructions (Back-end)

### 1. Clone the Repo
```bash
git clone https://github.com/<your-username>/evently.git
cd evently
```
### 2. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload
```

Backend runs at 👉 http://127.0.0.1:8000
Swagger docs 👉 http://127.0.0.1:8000/docs

## 🚀 Setup Instructions (Front-end)

### 1. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at 👉 http://localhost:3000

## Sample API Requests
### 1. Create Event
```bash
curl -X POST "http://127.0.0.1:8000/events/" \
-H "Content-Type: application/json" \
-d '{
  "name": "Tech Meetup",
  "location": "Bangalore",
  "start_time": "2025-09-12T10:00:00",
  "end_time": "2025-09-12T12:00:00",
  "max_capacity": 100
}'
```
### 2. List Events
```bash
curl -X GET "http://127.0.0.1:8000/events/"
```
### 3. 🗄 Database Schema

Using Alembic migration:
```bash
CREATE TABLE events (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    location VARCHAR(255) NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP NOT NULL,
    max_capacity INT NOT NULL
);
```
###  ✅ Tests

Run unit tests:
```bash
pytest -v
```
