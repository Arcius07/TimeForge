from pydantic import BaseModel
from datetime import time


class PostSchedule(BaseModel):
    title: str
    start_time: time
    end_time: time


class ScheduleResponse(BaseModel):
    id: int
    title: str
    start_time: time
    end_time: time

    class Config:
        from_attributes = True