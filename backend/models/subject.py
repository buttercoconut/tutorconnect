# models/subject.py
from sqlalchemy import Column, Integer, String
from .base import Base

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)

# Pydantic schemas
from pydantic import BaseModel

class SubjectCreate(BaseModel):
    name: str

class SubjectRead(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True
