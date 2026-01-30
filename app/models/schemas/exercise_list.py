from enum import Enum
from datetime import date
from pydantic import BaseModel, Field, HttpUrl, ConfigDict


class ExerciseListStatus(str, Enum):
    not_started = "not_started"
    in_progress = "in_progress"
    concluded = "concluded"


class ExerciseList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(..., description="Unique exercise list identifier.")

    # Required fields you requested
    subject: str = Field(
        ...,
        min_length=1,
        description="Subject/category, e.g., Mathematics, Physics, Chemistry, Biology, Geography, History, Portuguese, English.",
    )
    topic: str = Field(..., min_length=1, description="Topic of the material.")

    total_questions: int = Field(..., ge=1, description="Total number of questions in the list.")
    answered_questions: int = Field(..., ge=0, description="How many questions the student has answered.")

    status: ExerciseListStatus = Field(..., description="Progress status of the exercise list.")

    due_date: date | None = Field(None, description="Optional due/release date shown in the UI.")
    url: HttpUrl | None = Field(None, description="Link to open/start the exercise list.")
