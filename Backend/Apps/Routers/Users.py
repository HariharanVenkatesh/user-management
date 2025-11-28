from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status, Query
from sqlalchemy.orm import Session
from .. import DB, CRUDoperations, Schemas, Models
from ..Deps import admin_required, get_current_user
import os
from ..Configuration import settings
from typing import List, Optional
from fastapi.responses import FileResponse

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/", response_model=List[Schemas.UserOut], dependencies=[Depends(admin_required)])
def list_users(
    db: Session = Depends(DB.get_db),
    q: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    skip: int = 0,
    limit: int = 50
):
    query = db.query(Models.User)
    if q:
        q_like = f"%{q}%"
        query = query.filter((Models.User.name.ilike(q_like)) | (Models.User.email.ilike(q_like)))
    if state:
        query = query.filter(Models.User.state == state)
    if city:
        query = query.filter(Models.User.city == city)
    users = query.offset(skip).limit(limit).all()
    return users

@router.get("/{user_id}", response_model=Schemas.UserOut, dependencies=[Depends(admin_required)])
def get_user(user_id: int, db: Session = Depends(DB.get_db)):
    user = CRUDoperations.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{user_id}", response_model=Schemas.UserOut, dependencies=[Depends(admin_required)])
def update_user(user_id: int, payload: Schemas.UserUpdate, db: Session = Depends(DB.get_db)):
    user = CRUDoperations.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    updated = CRUDoperations.update_user(db, user, payload)
    return updated

@router.delete("/{user_id}", status_code=204, dependencies=[Depends(admin_required)])
def delete_user(user_id: int, db: Session = Depends(DB.get_db)):
    user = CRUDoperations.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    CRUDoperations.delete_user(db, user)
    return

@router.post("/{user_id}/upload", dependencies=[Depends(admin_required)])
def upload_profile(user_id: int, file: UploadFile = File(...), db: Session = Depends(DB.get_db)):
    user = CRUDoperations.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # basic validation
    if not file.content_type.startswith("image/"):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail="Only image files are allowed")
    upload_dir = settings.UPLOAD_DIR
    os.makedirs(upload_dir, exist_ok=True)
    filename = f"{user_id}_{file.filename}"
    file_path = os.path.join(upload_dir, filename)
    with open(file_path, "wb") as f:
        f.write(file.file.read())
    user.profile_image = f"/uploads/{filename}"
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"profile_image": user.profile_image}
