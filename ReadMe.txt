# Task Manager API

A **FastAPI** project for managing tasks with full CRUD operations, JWT authentication, and SQLite database.  
This API allows users to register, authenticate, create, read, and delete tasks securely.

---

## Features

- User registration and login with **JWT authentication**.
- Create, read, and delete tasks for each user.
- Database-backed with **SQLAlchemy + SQLite**.
- Input validation using **Pydantic schemas**.
- Secure password hashing with **PassLib**.
- API documentation via **Swagger UI**.

---

## Requirements

- Python 3.10+  
- FastAPI  
- Uvicorn  
- SQLAlchemy  
- PassLib  
- Python-Jose  

Install dependencies:

```bash
pip install -r requirements.txt
