from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings

from app.routes import (
    auth,
    destinations,
    packages,
    itinerary,
    customers,
    bookings,
    travelers,
    hotels,
    activities,
    guides,
    payments,
    reviews,
    notifications,
    dashboard,
    reports
)

app = FastAPI(
    title="Travel & Tour Operations Management Platform",
    description="Complete Travel & Tour Operations Management API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

origins = [
    origin.strip()
    for origin in settings.CORS_ORIGINS.split(",")
    if origin.strip()
]

if "*" in origins:
    origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "detail": str(exc)
        }
    )


app.include_router(auth.router, prefix="/api/v1")
app.include_router(destinations.router, prefix="/api/v1")
app.include_router(packages.router, prefix="/api/v1")
app.include_router(itinerary.router, prefix="/api/v1")
app.include_router(customers.router, prefix="/api/v1")
app.include_router(bookings.router, prefix="/api/v1")
app.include_router(travelers.router, prefix="/api/v1")
app.include_router(hotels.router, prefix="/api/v1")
app.include_router(activities.router, prefix="/api/v1")
app.include_router(guides.router, prefix="/api/v1")
app.include_router(payments.router, prefix="/api/v1")
app.include_router(reviews.router, prefix="/api/v1")
app.include_router(notifications.router, prefix="/api/v1")
app.include_router(dashboard.router, prefix="/api/v1")
app.include_router(reports.router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "application": "Travel & Tour Operations Management Platform",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }