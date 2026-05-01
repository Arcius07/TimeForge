from fastapi import FastAPI
from src.database import engine
from src import models
from src.routes import schedule

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(schedule.router)