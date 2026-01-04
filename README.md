# Tomoboshi FastAPI Project

A FastAPI application with PostgreSQL database and User CRUD operations.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure PostgreSQL connection in `.env`:
```
DATABASE_URL=postgresql://username:password@localhost:5432/dbname
```

3. Create the database:
```bash
createdb dbname
```

4. Run the application:
```bash
uvicorn app.main:app --reload
```

## API Endpoints

### Hello World
- `GET /` - Hello World message
- `GET /health` - Health check

### Users CRUD
- `POST /users/` - Create a new user
- `GET /users/` - Get all users (with pagination)
- `GET /users/{user_id}` - Get user by ID
- `PUT /users/{user_id}` - Update user
- `DELETE /users/{user_id}` - Delete user

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

