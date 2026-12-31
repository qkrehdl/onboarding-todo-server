import re
from datetime import date

from pydantic import BaseModel, ConfigDict, field_validator


class TodoWrite(BaseModel):
    due_date: date | None = None

    @field_validator("due_date", mode="before")
    @classmethod
    def validate_due_date(cls, value):
        if value is None or isinstance(value, date):
            return value
        if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            raise ValueError("마감일은 YYYY-MM-DD 형식이어야 합니다")
        return date.fromisoformat(value)


class TodoCreate(TodoWrite):
    title: str


class TodoUpdate(TodoWrite):
    title: str | None = None
    completed: bool | None = None


class TodoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    completed: bool
    due_date: date | None
    created_at: str
