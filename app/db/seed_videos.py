from app.db.session import SessionLocal
from app.models.video import Video

def seed_videos():
    db = SessionLocal()
    if db.query(Video).count() == 0:
        video = Video(
            title="Sample Video 1",
            description="Test movie",
            file_path="videos/sample_video.mp4"
        )
        db.add(video)
        db.commit()
        print("Sample video seeded")
    db.close()
