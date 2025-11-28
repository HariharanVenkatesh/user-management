from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Routers import Auth, Users
from Configuration import settings
from DB import engine
from Apps import Models
from fastapi.staticfiles import StaticFiles
import os

# ensure uploads directory exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

Models.Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# optional security headers middleware could be added

app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(Auth.router)
app.include_router(Users.router)
