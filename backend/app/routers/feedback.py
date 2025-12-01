""" Feedback API Endpoints """
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas import FeedbackCreate, FeedbackResponse, FeedbackTargetType
from app.crud import create_feedback, list_feedback

router = APIRouter(prefix="/feedback", tags=["Feedback"])


@router.post("/", response_model=FeedbackResponse)
async def submit_feedback(
    inp: FeedbackCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await create_feedback(db, current_user.id, inp)


@router.get("/", response_model=list[FeedbackResponse])
async def get_feedback(
    target_id: int,
    target_type: FeedbackTargetType,
    db: AsyncSession = Depends(get_db)
):
    return await list_feedback(db, target_id, target_type.value)
