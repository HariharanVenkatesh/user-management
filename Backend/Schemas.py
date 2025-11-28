from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional

class UserBase(BaseModel):
    name: str = Field(..., min_length=3)
    email: EmailStr
    phone: str = Field(..., min_length=7, max_length=15)
    address: Optional[str] = Field(None, max_length=150)
    state: str
    country: str
    city: str
    pincode: str = Field(..., min_length=4, max_length=10)

    @validator('name')
    def name_alpha(cls, v):
        # allow spaces and alphabets
        if not all(x.isalpha() or x.isspace() for x in v):
            raise ValueError('name must contain only letters and spaces')
        return v

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)  # further validation can be added

class UserUpdate(BaseModel):
    name: Optional[str]
    email: Optional[EmailStr]
    phone: Optional[str]
    address: Optional[str]
    state: Optional[str]
    country: Optional[str]
    city: Optional[str]
    pincode: Optional[str]
    role: Optional[str]

class UserOut(UserBase):
    id: int
    profile_image: Optional[str]
    role: str

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    refresh_token: str
