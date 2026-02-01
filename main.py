from fastapi import FastAPI
from app.api.routes import router
from app.db.init_db import init_db
from app.db.seed_users import seed_users
from app.db.seed_videos import seed_videos

app = FastAPI(title="Netflix Clone API")

@app.on_event("startup")
def startup_event():
    init_db()
    seed_users()
    seed_videos()

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}

