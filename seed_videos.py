from app.db.session import SessionLocal
from app.models.video import Video

db = SessionLocal()

video1 = Video(
    title="Sample Video 1",
    description="Test movie",
    file_path="videos/sample_video"
)

db.add(video1)
db.commit()
db.close()

print("Video seeded")
