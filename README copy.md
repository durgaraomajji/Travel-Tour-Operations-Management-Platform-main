# Travel & Tour Operations Management Platform

Complete FastAPI backend covering all assignment levels: authentication, destinations, packages, itinerary, customers, travelers, bookings, hotels, activities, guides, payments, cancellation/refund rules, reviews, advanced filtering/pagination, notifications, dashboard analytics, reports, audit logs, soft delete, rate limiting, CORS, SQLAlchemy, Alembic, PostgreSQL/SQLite, Docker and Pytest.

## Run locally

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Swagger: http://127.0.0.1:8000/docs

## Database

SQLite is the default for immediate testing. PostgreSQL is supported by setting DATABASE_URL in `.env`.

## Production migration

```bash
alembic revision --autogenerate -m "create travel tour schema"
alembic upgrade head
```

The included application also bootstraps tables with SQLAlchemy for easy local demonstration.

## Mandatory demo flow

Register → Login → Create Destination → Create Package → Add Itinerary → Create Booking → Add Travelers → Reserve Hotel → Assign Guide → Make Payment → Complete Tour → Review → Cancellation/Refund.

## Cancellation policy

15+ days: 90% refund; 7–14 days: 70%; 2–6 days: 40%; <2 days: 0%. Refund is capped by the amount actually paid.

## Roles

Super Admin, Tour Manager, Booking Agent, Customer, Tour Guide.

## Important API groups

- `/api/v1/auth`
- `/api/v1/destinations`
- `/api/v1/packages`
- `/api/v1/packages/{package_id}/itinerary`
- `/api/v1/customers`
- `/api/v1/bookings`
- `/api/v1/bookings/{booking_id}/travelers`
- `/api/v1/hotels`
- `/api/v1/hotel-reservations`
- `/api/v1/activities`
- `/api/v1/guides`
- `/api/v1/payments`
- `/api/v1/reviews`
- `/api/v1/notifications`
- `/api/v1/dashboard`
- `/api/v1/reports`
- `/api/v1/audit-logs`

## Seed demo data

```bash
python scripts/seed.py
```

Admin login: `admin@travel.com` / `Admin@12345`

## Tests

```bash
pytest -q
```

## Included production concerns

JWT access/refresh tokens, Argon2 hashing, RBAC, account activation/deactivation, validation, FK/unique/check constraints, soft delete, audit log model/API, rate limiting middleware, CORS, transaction-aware service methods, indexes, Alembic autogeneration baseline, background notification task support, reports, Docker, Postman and tests.
