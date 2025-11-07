# Expenses Backend

FastAPI backend for expenses tracking application.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env`

3. Run the application:
```bash
uvicorn app.main:app --reload
```

API available at `http://localhost:8000`

## API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Endpoints

- `GET /api/expenses` - Get all expenses with optional filters
- `GET /api/expenses/by-vendor` - Get expenses grouped by vendor
- `GET /api/expenses/by-month` - Get expenses grouped by month
- `POST /api/long-task` - Trigger a long-running background task

## Docker

```bash
docker build -t expenses-backend .
docker run -p 8000:8000 expenses-backend
```

## Testing

```bash
pytest tests/test_routes.py -v
```
