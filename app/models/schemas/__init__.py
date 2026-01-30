"""
schemas directory

This directory contains Pydantic models (Schemas).
In this MVC + Supabase architecture, these Schemas act as both the Model definitions (for validation)
and the View definitions (for serialization of API responses).

Since we are not using a traditional ORM (like SQLAlchemy), we don't have separate "DB Models".
These Pydantic schemas define the shape of data we expect to receive (Requests) and the shape of data we return (Responses).

Structure:
- Create separate files for different domains (e.g., `user.py`, `course.py`).
- Define Pydantic models inheriting from `BaseModel`.
"""
