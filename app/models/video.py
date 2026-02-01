from sqlalchemy import Column, Integer, String
from app.models.user import Base

class Video(Base):
    __tablename__ = "videos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    file_path = Column(String, nullable=False)
