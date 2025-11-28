from sqlalchemy.orm import Session
from .import Models, Schemas, Authentication
from typing import Optional
from fastapi import HTTPException, status

def get_user_by_email(db: Session, email: str):
    return db.query(Models.User).filter(Models.User.email == email).first()

def get_user_by_phone(db: Session, phone: str):
    return db.query(Models.User).filter(Models.User.phone == phone).first()

def get_user(db: Session, user_id: int):
    return db.query(Models.User).filter(Models.User.id == user_id).first()

def create_user(db: Session, user: Schemas.UserCreate, profile_image_path: Optional[str] = None, role: str = "user"):
    if get_user_by_email(db, user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    if get_user_by_phone(db, user.phone):
        raise HTTPException(status_code=400, detail="Phone already registered")

    password_hash = Authentication.get_password_hash(user.password)
    db_user = Models.User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password_hash=password_hash,
        profile_image=profile_image_path,
        address=user.address,
        state=user.state,
        country=user.country,
        city=user.city,
        pincode=user.pincode,
        role=role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, db_user: Models.User, updates: Schemas.UserUpdate, profile_image_path: Optional[str]=None):
    for field, value in updates.dict(exclude_unset=True).items():
        setattr(db_user, field, value)
    if profile_image_path:
        db_user.profile_image = profile_image_path
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, db_user: Models.User):
    db.delete(db_user)
    db.commit()
    return
