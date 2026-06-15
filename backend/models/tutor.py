# models/tutor.py
from sqlalchemy import Column, Integer, String, Float, Table, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

# association table for many-to-many between tutor and subject
 tutor_subject = Table(
    "tutor_subject",
    Base.metadata,
    Column("tutor_id", Integer, ForeignKey("tutors.id")),
    Column("subject_id", Integer, ForeignKey("subjects.id")),
)

class Tutor(Base):
    __tablename__ = "tutors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    rating = Column(Float, default=0.0)
    hourly_rate = Column(Float, nullable=False)
    location = Column(String, nullable=False)
    # relationships
    subjects = relationship("Subject", secondary=tutor_subject, back_populates="tutors")
    students = relationship("Student", secondary=student_tutor, back_populates="tutors")

# Pydantic schemas
from pydantic import BaseModel

class TutorCreate(BaseModel):
    name: str
    email: str
    hourly_rate: float
    location: str

class TutorRead(BaseModel):
    id: int
    name: str
    email: str
    rating: float
    hourly_rate: float
    location: str

    class Config:
        orm_mode = True
