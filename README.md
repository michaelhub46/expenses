# Expenses Tracker Application

Full-stack web application for tracking and visualizing company expenses.

## Tech Stack

- **Backend**: FastAPI, MongoDB, Docker
- **Frontend**: Vue 3, Vuetify, Chart.js, Docker

## Quick Start

### Docker Compose (Recommended)

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Local Development

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Features

- Monthly expenses chart with spending trends
- Vendor summary table with totals
- Raw data table with pagination
- Advanced multi-select filters for vendors and GL accounts
- Real-time data updates

## API Endpoints

- `GET /api/expenses` - Get expenses with optional filters
- `GET /api/expenses/by-vendor` - Expenses grouped by vendor
- `GET /api/expenses/by-month` - Expenses grouped by month
- `GET /api/vendors` - List all vendors
- `GET /api/gl-accounts` - List all GL accounts
- `POST /api/long-task` - Trigger background task

## Database

MongoDB with collections:
- **spend** - Expense records (year, month, vendor_id, gl_account, amount)
- **vendor** - Vendor information (name)
