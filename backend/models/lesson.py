# models/lesson.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from .base import Base

class Lesson(Base):
    __tablename__ = "lessons"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    tutor_id = Column(Integer, ForeignKey("tutors.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    scheduled_at = Column(DateTime, nullable=False)
    duration_minutes = Column(Integer, nullable=False)
    status = Column(String, default="scheduled")
    rating = Column(Float)

    student = relationship("Student")
    tutor = relationship("Tutor")
    subject = relationship("Subject")

# Pydantic schemas
from pydantic import BaseModel
from datetime import datetime

class LessonCreate(BaseModel):
    student_id: int
    tutor_id: int
    subject_id: int
    scheduled_at: datetime
    duration_minutes: int

class LessonRead(BaseModel):
    id: int
    student_id: int
    tutor_id: int
    subject_id: int
    scheduled_at: datetime
    duration_minutes: int
    status: str
    rating: float | None

    class Config:
        orm_mode = True
