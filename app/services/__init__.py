"""
services directory

This directory contains the Business Logic Layer.
Separating logic from Controllers makes the code more testable and reusable.

Responsibilities:
- Contain the core business rules.
- interact with the Database (via `app.db.supabase`).
- Perform complex calculations or data transformations.

Flow:
    Controller -> Service -> Database -> Service -> Controller
"""
