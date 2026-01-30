# back.v0.professorluismaia

This is the backend for the Professor Luis Maia project, built with **FastAPI** and **Supabase**.

## Architecture
The project follows an MVC-inspired architecture suited for FastAPI:
- **Models/Schemas** (`app/schemas`): Pydantic models acting as data schemas.
- **Views**: Implicitly handled by FastAPI via Pydantic response models.
- **Controllers** (`app/controllers`): API Routers handling HTTP requests.
- **Services** (`app/services`): Business logic layer.
- **Data Layer** (`app/db`): Supabase client configuration.

## Setup

1. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**:
   - Rename `.env.example` (or similar) to `.env` if you have one.
   - Fill in your `SUPABASE_URL` and `SUPABASE_KEY`.

4. **Run the Server**:
   ```bash
   poetry run python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

## Folder Structure
- `app/`: Main application code.
- `app/core/`: Configuration.
- `app/controllers/`: API Endpoints.
- `app/services/`: Business logic.
- `app/db/`: Database connection (Supabase).
- `app/schemas/`: Data validation models.
