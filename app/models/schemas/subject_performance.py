from __future__ import annotations

from datetime import date
from pydantic import BaseModel, Field, ConfigDict, model_validator


class Performance(BaseModel):
    """
    Per-subject performance snapshot (e.g., for the 'Performance by Subject' bars).
    """
    model_config = ConfigDict(extra="forbid")

    subject: str = Field(..., min_length=1, description="Subject name (e.g., Mathematics).")

    # Lessons / attendance
    lessons_total: int = Field(..., ge=0, description="Total lessons considered in the period.")
    lessons_concluded: int = Field(..., ge=0, description="Number of concluded lessons.")
    lessons_cancelled: int = Field(..., ge=0, description="Number of cancelled lessons.")
    lessons_missed: int = Field(..., ge=0, description="Number of missed/absent lessons.")

    # Questions / practice
    questions_total: int | None = Field(None, ge=0, description="Total questions available (if known).")
    questions_solved: int = Field(..., ge=0, description="Number of questions solved.")
    questions_correct: int = Field(..., ge=0, description="Number of correct answers.")

    # Optional but useful fields
    average_grade: float | None = Field(None, ge=0, le=10, description="Average grade for the subject (0–10).")
    performance_points: int | None = Field(
        None, ge=0, le=100, description="Performance score shown as as points (0–100)."
    )
    attendance_points: int | None = Field(
        None, ge=0, le=100, description="Attendance score shown as as points (0–100)."
    )
    period_start: date | None = Field(None, description="Start date of the period used for this snapshot.")
    period_end: date | None = Field(None, description="End date of the period used for this snapshot.")
    updated_at: date | None = Field(None, description="Snapshot last update date (server-side).")

    @model_validator(mode="after")
    def validate_consistency(self) -> "Performance":
        # Basic logical checks (keep them permissive if your backend aggregates differently)
        if self.lessons_concluded + self.lessons_cancelled + self.lessons_missed > self.lessons_total:
            raise ValueError("Lesson counts cannot exceed lessons_total.")
        if self.questions_correct > self.questions_solved:
            raise ValueError("questions_correct cannot exceed questions_solved.")
        if self.questions_total is not None and self.questions_solved > self.questions_total:
            raise ValueError("questions_solved cannot exceed questions_total.")
        return self


class PerformanceList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[Performance] = Field(..., description="Performance entries, one per subject.")

    # Optional overall KPIs (like the top cards in the UI)
    total_lessons_concluded: int | None = Field(None, ge=0, description="Total concluded lessons across subjects.")
    overall_attendance_percent: float | None = Field(None, ge=0, le=100, description="Overall attendance (0–100).")
    total_questions_solved: int | None = Field(None, ge=0, description="Total solved questions across subjects.")
    overall_average_grade: float | None = Field(None, ge=0, le=10, description="Overall average grade (0–10).")
    period_start: date | None = Field(None, description="Start date of the overall period.")
    period_end: date | None = Field(None, description="End date of the overall period.")
 