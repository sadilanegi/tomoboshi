from fastapi import FastAPI
from app.routers import users
from app.database import engine, Base
from app import models

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tomoboshi API",
    description="FastAPI application with PostgreSQL and PostGIS",
    version="1.0.0"
)

# Hello World endpoint
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Include routers
app.include_router(users.router)

