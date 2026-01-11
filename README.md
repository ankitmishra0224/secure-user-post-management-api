# 🚀 Secure User & Post Management API

A production-ready backend REST API built with **FastAPI**, featuring **JWT authentication**, **secure password hashing**, **user & post management**, and **database migrations using Alembic**.

This project follows **industry-standard backend architecture** and is suitable for real-world applications.

---

## 🧱 Tech Stack

- **FastAPI** – High-performance Python web framework  
- **SQLAlchemy ORM** – Database interaction  
- **Alembic** – Database migrations  
- **PostgreSQL** – Relational database  
- **JWT Authentication** – Access & refresh tokens  
- **Pydantic v2** – Request & response validation  
- **bcrypt** – Secure password hashing  

---

---

## 🔐 Features

### Authentication & Security
- User registration with hashed passwords (bcrypt)
- Login with JWT access & refresh tokens
- Token refresh mechanism
- Protected routes using FastAPI dependencies

### Role-Based Access Control (RBAC)
- Role-based authorization using JWT
- Admin users can update/delete any post
- Regular users can update/delete only their own posts
- Ownership checks enforced at API level

### User Management
- Create users
- Fetch authenticated user profile
- Secure access using JWT authentication

### Post Management
- Create posts (authenticated users only)
- Update/delete posts with ownership & role validation
- User–post relationship handling

### Database
- PostgreSQL database
- Alembic migrations for schema versioning
- Environment-based configuration using `.env`

---

## 🔑 Authentication Flow

1. User registers → password is hashed  
2. User logs in → receives:
   - `access_token`
   - `refresh_token`
3. Access protected routes using: Authorization: Bearer <access_token>