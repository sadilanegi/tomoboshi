from sqlalchemy.orm import Session
from sqlalchemy import func
from geoalchemy2 import functions
from geoalchemy2.shape import to_shape
from app import models, schemas

def get_user(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user and user.location:
        point = to_shape(user.location)
        user.latitude = point.y
        user.longitude = point.x
    return user

def get_user_by_email(db: Session, email: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if user and user.location:
        point = to_shape(user.location)
        user.latitude = point.y
        user.longitude = point.x
    return user

def get_user_by_username(db: Session, username: str):
    user = db.query(models.User).filter(models.User.username == username).first()
    if user and user.location:
        point = to_shape(user.location)
        user.latitude = point.y
        user.longitude = point.x
    return user

def get_users(db: Session, skip: int = 0, limit: int = 100):
    users = db.query(models.User).offset(skip).limit(limit).all()
    for user in users:
        if user.location:
            point = to_shape(user.location)
            user.latitude = point.y
            user.longitude = point.x
    return users

def create_user(db: Session, user: schemas.UserCreate):
    user_data = user.dict()
    latitude = user_data.pop('latitude', None)
    longitude = user_data.pop('longitude', None)
    
    # Create location geometry if lat/lng provided
    if latitude is not None and longitude is not None:
        from geoalchemy2 import WKTElement
        user_data['location'] = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
    
    db_user = models.User(**user_data)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Convert location back to lat/lng for response
    if db_user.location:
        point = to_shape(db_user.location)
        db_user.latitude = point.y
        db_user.longitude = point.x
    
    return db_user

def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        update_data = user_update.dict(exclude_unset=True)
        latitude = update_data.pop('latitude', None)
        longitude = update_data.pop('longitude', None)
        
        # Update location if lat/lng provided
        if latitude is not None and longitude is not None:
            from geoalchemy2 import WKTElement
            db_user.location = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
        elif latitude is None and longitude is None and 'location' not in update_data:
            # Keep existing location if not updating
            pass
        
        for field, value in update_data.items():
            setattr(db_user, field, value)
        db.commit()
        db.refresh(db_user)
        
        # Convert location back to lat/lng for response
        if db_user.location:
            point = to_shape(db_user.location)
            db_user.latitude = point.y
            db_user.longitude = point.x
    
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user

def get_users_near_location(db: Session, latitude: float, longitude: float, radius_km: float = 10.0, skip: int = 0, limit: int = 100):
    """Get users within radius_km of the given location"""
    from geoalchemy2 import WKTElement
    point = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
    
    # ST_DWithin uses meters, so convert km to meters
    radius_meters = radius_km * 1000
    
    users = db.query(models.User).filter(
        func.ST_DWithin(
            models.User.location,
            point,
            radius_meters
        )
    ).offset(skip).limit(limit).all()
    
    # Convert locations to lat/lng for response
    for user in users:
        if user.location:
            point_shape = to_shape(user.location)
            user.latitude = point_shape.y
            user.longitude = point_shape.x
    
    return users

def get_users_within_distance(db: Session, latitude: float, longitude: float, max_distance_km: float, skip: int = 0, limit: int = 100):
    """Get users within max_distance_km, ordered by distance"""
    from geoalchemy2 import WKTElement
    point = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
    
    # Calculate distance in meters and convert to km
    users = db.query(
        models.User,
        func.ST_Distance(models.User.location, point).label('distance_meters')
    ).filter(
        models.User.location.isnot(None)
    ).having(
        func.ST_Distance(models.User.location, point) <= max_distance_km * 1000
    ).order_by('distance_meters').offset(skip).limit(limit).all()
    
    result = []
    for user, distance_meters in users:
        if user.location:
            point_shape = to_shape(user.location)
            user.latitude = point_shape.y
            user.longitude = point_shape.x
        user.distance_km = distance_meters / 1000.0
        result.append(user)
    
    return result

