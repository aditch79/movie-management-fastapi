# Movie Management System (FastAPI)

A RESTful API project built using FastAPI and MySQL.

## Features

- Genre CRUD APIs
- Movie CRUD APIs
- One-to-Many Relationship
- Server-side Pagination
- SQLAlchemy ORM
- MySQL Database

---

# Tech Stack

- FastAPI
- SQLAlchemy
- MySQL
- Pydantic
- Uvicorn

---

# Installation Steps

## 1. Clone Repository

```bash
git clone <your-repository-link>
```

## 2. Move into Project Folder

```bash
cd movie-management-fastapi
```

## 3. Create Virtual Environment

```bash
python -m venv venv
```

## 4. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Database Setup

Create MySQL database:

```sql
CREATE DATABASE movie_db;
```

Update database credentials in:

```txt
app/database.py
```

---

# Run Server

```bash
uvicorn app.main:app --reload
```

---

# Swagger API Documentation

```txt
http://127.0.0.1:8000/docs
```

---

# Database Design

## genres table

| Column | Type |
|---|---|
| id | Integer |
| name | String |
| description | String |

## movies table

| Column | Type |
|---|---|
| id | Integer |
| title | String |
| director | String |
| release_year | Integer |
| genre_id | ForeignKey |

---

# Relationship

One Genre can contain multiple Movies.

Each Movie belongs to one Genre.
