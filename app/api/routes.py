print(">>> LOADED NEW ROUTES.PY WITH JWT <<<")

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.auth import authenticate_user
from app.db.session import SessionLocal
from app.models.video import Video
from fastapi.responses import FileResponse
from fastapi import Depends
from app.core.deps import get_current_user
import os

router = APIRouter(prefix="")

class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/auth/login")
def login(data: LoginRequest):
    token = authenticate_user(data.email, data.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token, "token_type": "bearer"}

@router.get("/ping")
def ping():
    return {"message": "pong"}

@router.get("/videos")
def list_videos(user: str = Depends(get_current_user)):
    db = SessionLocal()
    videos = db.query(Video).all()
    db.close()
    return videos

@router.get("/videos/{video_id}")
def get_video(video_id: int):
    db = SessionLocal()
    video = db.query(Video).filter(Video.id == video_id).first()
    db.close()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    return video

@router.get("/stream/{video_id}")
def stream_video(video_id: int):
    db = SessionLocal()
    video = db.query(Video).filter(Video.id == video_id).first()
    db.close()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    if not os.path.exists(video.file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return FileResponse(video.file_path, media_type="video/mp4")

