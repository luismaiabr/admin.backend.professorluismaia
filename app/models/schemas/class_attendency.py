from __future__ import annotations

from enum import Enum
from datetime import date, datetime, time
from pydantic import BaseModel, Field, ConfigDict, model_validator


class AttendanceStatus(str, Enum):
    concluded = "concluded"
    cancelled = "cancelled"
    missed = "missed"  # faltou


class AttendanceLesson(BaseModel):
    """
    One lesson entry inside the attendance history.
    """
    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(None, description="Unique lesson identifier (if available).")
    subject: str | None = Field(None, min_length=1, description="Subject name (optional).")
    teacher_name: str | None = Field(None, min_length=1, description="Teacher's display name (optional).")

    lesson_date: date = Field(..., description="Lesson date (local).")
    start_time: time | None = Field(None, description="Start time (local), if known.")
    end_time: time | None = Field(None, description="End time (local), if known.")

    status: AttendanceStatus = Field(..., description="Attendance status for the lesson.")
    cancellation_reason: str | None = Field(
        None, min_length=1, description="Reason for cancellation (only when status=cancelled)."
    )
    notes: str | None = Field(None, description="Optional notes, e.g., justification for absence.")

    created_at: datetime | None = Field(None, description="When this entry was created (server-side).")
    updated_at: datetime | None = Field(None, description="When this entry was last updated (server-side).")

    @model_validator(mode="after")
    def validate_rules(self) -> "AttendanceLesson":
        if self.status != AttendanceStatus.cancelled and self.cancellation_reason is not None:
            raise ValueError("cancellation_reason is only allowed when status=cancelled.")
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time.")
        return self


class AttendanceHistory(BaseModel):
    """
    Attendance history over a date range (start_date..end_date).
    Designed to power a calendar/heatmap view.
    """
    model_config = ConfigDict(extra="forbid")

    start_date: date = Field(..., description="Start date (inclusive) of the history range.")
    end_date: date = Field(..., description="End date (inclusive) of the history range.")

    lessons: list[AttendanceLesson] = Field(..., description="Lessons within the range.")

    # Useful derived/summary fields (optional)
    total_concluded: int | None = Field(None, ge=0, description="Total concluded lessons in the range.")
    total_cancelled: int | None = Field(None, ge=0, description="Total cancelled lessons in the range.")
    total_missed: int | None = Field(None, ge=0, description="Total missed lessons in the range.")
    attendance_percent: float | None = Field(None, ge=0, le=100, description="Attendance percentage (0–100).")

    @model_validator(mode="after")
    def validate_date_range(self) -> "AttendanceHistory":
        if self.end_date < self.start_date:
            raise ValueError("end_date must be on/after start_date.")
        return self
