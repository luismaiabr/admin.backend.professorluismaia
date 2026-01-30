from __future__ import annotations

from enum import Enum
from datetime import date, datetime, time
from pydantic import BaseModel, Field, ConfigDict, model_validator


class ScheduleRequestStatus(str, Enum):
    pending = "pending"      # created, awaiting confirmation/processing
    confirmed = "confirmed"  # booking confirmed
    rejected = "rejected"    # could not be booked (slot taken, etc.)
    cancelled = "cancelled"  # cancelled by user/admin


class LessonScheduling(BaseModel):
    """
    Lesson booking payload + lifecycle fields.
    Matches a UI where the user selects a date and an available time slot and confirms.
    """
    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(None, description="Scheduling request id (server-generated).")

    student_id: str = Field(..., min_length=1, description="Student identifier.")
    responsible_id: str = Field(..., min_length=1, description="Responsible person identifier.")

    details: str = Field(..., min_length=1, description="Obligatory details for the lesson.")
    

    lesson_date: date = Field(..., description="Selected date (local).")
    start_time: time = Field(..., description="Selected slot start time (local).")
    end_time: time = Field(..., description="Selected slot end time (local).")
    teacher_name: str = Field(..., min_length=1, description="Teacher's display name.")
    status: ScheduleRequestStatus = Field(
        ScheduleRequestStatus.pending,
        description="Scheduling status (pending by default).",
    )

    timezone: str | None = Field(
        None,
        description="IANA timezone (e.g., America/Fortaleza) used to interpret local date/time.",
        examples=["America/Fortaleza"],
    )

    notes: str | None = Field(None, description="Optional notes from the student/guardian.")
    created_at: datetime | None = Field(None, description="When the request was created (server-side).")
    updated_at: datetime | None = Field(None, description="When the request was last updated (server-side).")

    @model_validator(mode="after")
    def validate_time_range(self) -> "LessonScheduling":
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time.")
        return self
