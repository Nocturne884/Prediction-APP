from fastapi import FastAPI
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


app = FastAPI(title="Student Wellness Guardian API")
class CheckInInput(BaseModel):
    sleep_hours: Optional[float] = Field(default=None, ge=0, le=24)
    sleep_range: Optional[str] = None
    activity_minutes: int = Field(ge=0, le=1440)
    meals_today: int = Field(ge=0, le=4)
    recorded_at: datetime

@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/check-ins")
def create_check_in(check_in: CheckInInput):
    return {
        "received": True,
        "check_in": check_in,
    }