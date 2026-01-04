from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Check if username already exists
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already taken")
    
    return crud.create_user(db=db, user=user)

@router.get("/", response_model=List[schemas.UserResponse])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@router.get("/{user_id}", response_model=schemas.UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.put("/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int, user: schemas.UserUpdate, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if email is being updated and already exists
    if user.email and user.email != db_user.email:
        existing_user = crud.get_user_by_email(db, email=user.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    # Check if username is being updated and already exists
    if user.username and user.username != db_user.username:
        existing_user = crud.get_user_by_username(db, username=user.username)
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already taken")
    
    return crud.update_user(db=db, user_id=user_id, user_update=user)

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    crud.delete_user(db=db, user_id=user_id)
    return None

# Spatial query endpoints
@router.get("/near/{latitude}/{longitude}", response_model=List[schemas.UserResponse])
def get_users_near_location(
    latitude: float,
    longitude: float,
    radius_km: float = 10.0,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get users within radius_km of the given location (latitude, longitude)"""
    if not (-90 <= latitude <= 90):
        raise HTTPException(status_code=400, detail="Latitude must be between -90 and 90")
    if not (-180 <= longitude <= 180):
        raise HTTPException(status_code=400, detail="Longitude must be between -180 and 180")
    if radius_km <= 0:
        raise HTTPException(status_code=400, detail="Radius must be greater than 0")
    
    users = crud.get_users_near_location(
        db=db,
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km,
        skip=skip,
        limit=limit
    )
    return users

@router.get("/within/{latitude}/{longitude}/{max_distance_km}", response_model=List[schemas.UserResponse])
def get_users_within_distance(
    latitude: float,
    longitude: float,
    max_distance_km: float,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get users within max_distance_km, ordered by distance from the given location"""
    if not (-90 <= latitude <= 90):
        raise HTTPException(status_code=400, detail="Latitude must be between -90 and 90")
    if not (-180 <= longitude <= 180):
        raise HTTPException(status_code=400, detail="Longitude must be between -180 and 180")
    if max_distance_km <= 0:
        raise HTTPException(status_code=400, detail="Max distance must be greater than 0")
    
    users = crud.get_users_within_distance(
        db=db,
        latitude=latitude,
        longitude=longitude,
        max_distance_km=max_distance_km,
        skip=skip,
        limit=limit
    )
    return users

