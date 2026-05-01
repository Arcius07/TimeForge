from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.schema import PostSchedule, ScheduleResponse
from src import models

router = APIRouter()


@router.post("/schedule", response_model=ScheduleResponse)
def create_schedule(post_schedule: PostSchedule, db: Session = Depends(get_db)):
    new_post = models.Schedule(
        title=post_schedule.title,
        start_time=str(post_schedule.start_time),
        end_time=str(post_schedule.end_time)
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/schedule", response_model=list[ScheduleResponse])
def read_schedule(db: Session = Depends(get_db)):
    return db.query(models.Schedule).all()

@router.delete("/clear")
def clear_db(db: Session = Depends(get_db)):
    db.query(models.Schedule).delete()
    db.commit()
    return {"message": "All data cleared"}