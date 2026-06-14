# 💰 Expense Tracker API

A simple backend API built with **FastAPI** that allows users to track their daily expenses securely using JWT authentication.

---

## 🚀 Features

- User registration and login
- JWT authentication
- Create, read, update, and delete expenses
- Each user can only access their own expenses
- Relationship between Users and Expenses using SQLAlchemy ORM
- Expense summary (total calculation)
- Secure password hashing

---

## 🛠️ Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite / PostgreSQL (depending on setup)
- JWT (Authentication)
- Pydantic

---

## 📁 Project Structure


routers/
authorization/
models.py
schemas.py
database.py
main.py
access_token.py
hashing_password.py

---

## 🔐 Authentication Flow

1. User registers
2. User logs in
3. JWT token is generated
4. Token is used to access protected routes
5. Each expense is linked to the logged-in user

---

## 📌 API Endpoints

### 👤 User Routes

- `POST /register` → Create new user  
- `POST /login` → Login user and get token  

---

### 💸 Expense Routes

- `POST /expenses` → Create expense  
- `GET /show/expenses` → Get all user expenses  
- `PUT /update/{id}` → Update expense  
- `DELETE /delete/{id}` → Delete expense  

---

## 🧠 Key Concepts Learned

- FastAPI dependency injection
- JWT authentication
- Password hashing
- SQLAlchemy relationships
- CRUD operations
- User authorization (ownership-based access)

---

## ▶️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/your-username/expense-tracker-api.git
2. Install dependencies
pip install -r requirements.txt
3. Run the ser
uvicorn main:app --reload
4. Open Api docs
http://127.0.0.1:8000/docs
