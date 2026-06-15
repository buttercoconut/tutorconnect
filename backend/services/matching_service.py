# services/matching_service.py
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from ..models.tutor import Tutor
from ..models.subject import Subject
from ..models.student import Student

# Simple matching algorithm: filter tutors by subject, location, hourly_rate <= budget, and compute a score
async def match_tutors(session: AsyncSession, student_id: int, subject_name: str, location: str, budget: float, limit: int = 5) -> List[Tutor]:
    # get subject id
    result = await session.execute(select(Subject).where(Subject.name == subject_name))
    subject = result.scalar_one_or_none()
    if not subject:
        return []
    # query tutors
    stmt = (
        select(Tutor)
        .join(Tutor.subjects)
        .where(
            Subject.id == subject.id,
            Tutor.location == location,
            Tutor.hourly_rate <= budget,
        )
        .order_by(Tutor.rating.desc(), Tutor.hourly_rate.asc())
        .limit(limit)
    )
    tutors = (await session.execute(stmt)).scalars().all()
    return tutors
