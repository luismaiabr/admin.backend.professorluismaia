from datetime import date as Date, datetime, time
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class LessonStatus(str, Enum):
    pending = "pending"
    confirmed = "confirmed"
    rejected = "rejected"
    cancelled = "cancelled"
    concluded = "concluded"
    missed = "missed"


class Slot(BaseModel):
    """
    Represents an available time slot opened by a teacher.
    Use this for the 'Available Hours' grid in the frontend.
    """
    model_config = ConfigDict(extra="forbid")

    id: UUID = Field(..., description="Unique identifier for the slot.")
    teacher_id: UUID = Field(..., description="Teacher identifier.")
    
    date: Date = Field(..., description="Slot date.")
    start_time: time = Field(..., description="Start time.")
    end_time: time = Field(..., description="End time.")
    
    is_booked: bool = Field(False, description="Whether this slot has been booked.")


class Lesson(BaseModel):
    """
    Represents a booked class (Lesson).
    This maps to the 'classes' table.
    """
    model_config = ConfigDict(extra="forbid")

    id: UUID = Field(..., description="Unique identifier for the lesson.")
    teacher_id: Optional[UUID] = Field(None, description="Teacher identifier.")
    student_id: UUID = Field(..., description="Student identifier (The one who booked).")

    subject: str = Field(..., min_length=1, description="Subject name, e.g., Mathematics.")
    topic: Optional[str] = Field(None, description="Lesson topic/title, e.g., Quadratic Equations.")

    date: Date = Field(..., description="Lesson date.")
    start_time: time = Field(..., description="Start time.")
    end_time: time = Field(..., description="End time.")
    timezone: Optional[str] = Field(None, description="Timezone of the lesson.")

    status: Optional[LessonStatus] = Field(None, description="Lesson lifecycle status.")
    
    notes: Optional[str] = Field(None, description="Additional notes for the lesson.")
    meeting_link: Optional[str] = Field(None, description="Link to the online meeting.")

    created_at: Optional[datetime] = Field(None, description="Creation timestamp.")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp.")


class ClassList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    classes: list[Lesson] = Field(..., description="List of lessons.")