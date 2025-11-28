from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from .. import Schemas, CRUDoperations, DB, Authentication
from ..Configuration import settings

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register", response_model=Schemas.UserOut)
def register(user: Schemas.UserCreate, db: Session = Depends(DB.get_db)):
    created = CRUDoperations.create_user(db=db, user=user)
    return created

@router.post("/login", response_model=Schemas.Token)
def login(payload: dict = Body(...), db: Session = Depends(DB.get_db)):
    identifier = payload.get("identifier")
    password = payload.get("password")
    if not identifier or not password:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail="Identifier and password required")
    user = CRUDoperations.get_user_by_email(db, identifier) or CRUDoperations.get_user_by_phone(db, identifier)
    if not user or not Authentication.verify_password(password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access_token = Authentication.create_access_token(user.id)
    refresh_token = Authentication.create_refresh_token(user.id)
    return {"access_token": access_token, "refresh_token": refresh_token}
