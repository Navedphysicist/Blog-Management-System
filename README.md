# Blog Management System

A simple blog management system built with FastAPI and SQLAlchemy that provides RESTful API endpoints for creating, reading, updating, and deleting blog posts.

## Prerequisites

Check if Python is installed:
```bash
python --version
# or
python3 --version
```

**Required**: Python 3.8 or higher

## Setup

### Option 1: Using UV Package Manager (Recommended)

1. **Install UV** (if not already installed):
   ```bash
   pip install uv
   ```

2. **Create virtual environment**:
   ```bash
   uv venv
   ```

3. **Activate virtual environment**:
   ```bash
   # Mac/Linux
   source .venv/bin/activate
   
   # Windows
   .venv\Scripts\activate
   ```

4. **Add packages**:
   ```bash
   uv add fastapi uvicorn sqlalchemy
   ```

5. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```

### Option 2: Using pip

1. **Create virtual environment**:
   ```bash
   # Mac/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. **Install packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```

## What's in requirements.txt

The `requirements.txt` file contains the essential packages:
- `fastapi` - Web framework for building APIs
- `uvicorn` - ASGI server to run the application
- `sqlalchemy` - Database ORM

## Access the Application

- **API**: http://127.0.0.1:8000
- **Documentation**: http://127.0.0.1:8000/docs

## Project Structure

```
Blog Management System/
├── db/
│   ├── database.py
│   └── models.py
├── routers/
│   └── blog.py
├── main.py
├── schemas.py
├── requirements.txt
└── README.md
```

## Available Routes

This project provides the following main routes:
- **GET** `/` - Health check endpoint
- **POST** `/blog/` - Create a new blog post
- **GET** `/blog/` - Get all blog posts
- **PUT** `/blog/{id}` - Update a blog post
- **PATCH** `/blog/{id}` - Partially update a blog post
- **DELETE** `/blog/{id}` - Delete a blog post

Check the interactive documentation at http://127.0.0.1:8000/docs to explore all available API endpoints and test them directly.