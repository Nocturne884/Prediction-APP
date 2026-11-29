from datetime import datetime
from typing import Generator, Literal, Optional
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from pydantic import BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, SessionLocal, engine
from models import CheckInRecord


class CheckInInput(BaseModel):
    sleep_hours: Optional[float] = Field(default=None, ge=0, le=24)
    sleep_range: Optional[Literal['under6', '6to8', 'over8']] = None
    activity_minutes: int = Field(ge=0, le=1440)
    meals_today: int = Field(ge=0, le=4)
    recorded_at: datetime

    @model_validator(mode='after')
    def validate_sleep_choice(self):
        if (self.sleep_hours is None) == (self.sleep_range is None):
            raise ValueError('Provide either exact sleep hours or a sleep range.')
        return self


class CheckInResponse(CheckInInput):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title='Student Wellness Guardian API',
    lifespan=lifespan,
)


def get_db() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session


@app.get('/health')
def health_check():
    return {'status': 'ok'}


@app.post('/check-ins', response_model=CheckInResponse, status_code=201)
def create_check_in(
    check_in: CheckInInput,
    session: Session = Depends(get_db),
):
    record = CheckInRecord(**check_in.model_dump())
    session.add(record)
    session.commit()
    session.refresh(record)
    return record


@app.get('/check-ins', response_model=list[CheckInResponse])
def list_check_ins(session: Session = Depends(get_db)):
    statement = select(CheckInRecord).order_by(CheckInRecord.recorded_at.desc())
    return session.scalars(statement).all()
