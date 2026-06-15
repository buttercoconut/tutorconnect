# models/student.py
from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

# association table for many-to-many between student and tutor
student_tutor = Table(
    "student_tutor",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id")),
    Column("tutor_id", Integer, ForeignKey("tutors.id")),
)

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    # relationships
    tutors = relationship("Tutor", secondary=student_tutor, back_populates="students")

# Pydantic schemas
from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str

class StudentRead(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True
