# routes/tutor_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.tutor import TutorCreate, TutorRead, Tutor
from ..services.matching_service import match_tutors
from ..config import settings
from ..database import get_session

router = APIRouter(prefix="/tutors", tags=["tutors"])

@router.post("/", response_model=TutorRead, status_code=status.HTTP_201_CREATED)
async def create_tutor(tutor_in: TutorCreate, session: AsyncSession = Depends(get_session)):
    tutor = Tutor(**tutor_in.dict())
    session.add(tutor)
    await session.commit()
    await session.refresh(tutor)
    return tutor

@router.get("/", response_model=list[TutorRead])
async def list_tutors(session: AsyncSession = Depends(get_session)):
    tutors = (await session.execute(select(Tutor))).scalars().all()
    return tutors

@router.get("/match", response_model=list[TutorRead])
async def get_matching_tutors(subject: str, location: str, budget: float, session: AsyncSession = Depends(get_session)):
    tutors = await match_tutors(session, student_id=0, subject_name=subject, location=location, budget=budget)
    if not tutors:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No tutors found")
    return tutors
