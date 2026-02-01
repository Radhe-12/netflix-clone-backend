import time
from sqlalchemy.exc import OperationalError
from app.db.session import engine
from app.models.user import Base
from app.models.video import Video  # ensure model is registered

def init_db():
    retries = 10
    while retries > 0:
        try:
            Base.metadata.create_all(bind=engine)
            print("DB connected and tables created")
            return
        except OperationalError:
            print("DB not ready yet, retrying in 3 seconds...")
            retries -= 1
            time.sleep(3)

    raise RuntimeError("Database not reachable after retries")

