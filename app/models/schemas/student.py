from typing import Optional
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

# Reuse the Enum from register_payload to ensure consistency
from app.models.schemas.register_payload import StudentGradeLevel

class Student(BaseModel):
    """
    Represents a student entity, mapping to the 'public.students' table.
    """
    model_config = ConfigDict(extra="ignore", from_attributes=True)

    id: UUID = Field(..., description="Unique identifier for the student (FK to profiles.id).")
    
    grade_level: Optional[StudentGradeLevel] = Field(
        None, 
        description="Student's grade level."
    )
    
    school_name: Optional[str] = Field(None, description="Name of the student's school.")
    
    responsible_id: Optional[UUID] = Field(
        None, 
        description="ID of the responsible party (FK to responsibles.id)."
    )
    
    balance: int = Field(0, description="Student's credit balance for booking classes.")

    created_at: Optional[datetime] = Field(None, description="Record creation timestamp.")
