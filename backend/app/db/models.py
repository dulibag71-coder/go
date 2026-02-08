from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    videos = relationship("SwingVideo", back_populates="owner")

class SwingVideo(Base):
    __tablename__ = "swing_videos"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    file_path = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    owner = relationship("User", back_populates="videos")
    analysis = relationship("AnalysisResult", back_populates="video", uselist=False)

class AnalysisResult(Base):
    __tablename__ = "analysis_results"
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("swing_videos.id"))
    metrics = Column(JSON) # Stability, Tempo, etc.
    coach_feedback = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    video = relationship("SwingVideo", back_populates="analysis")
