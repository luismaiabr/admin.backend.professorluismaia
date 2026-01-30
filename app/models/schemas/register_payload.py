from enum import Enum
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID

class StudentGradeLevel(str, Enum):
    FUNDAMENTAL_1 = "Ensino Fundamental 1 (1º ao 5º ano)"
    FUNDAMENTAL_2 = "Ensino Fundamental 2 (6º ao 9º ano)"
    MEDIO = "Ensino Médio (1º ao 3º ano)"


class ResponsibleRegistration(BaseModel):
    full_name: str = Field(..., min_length=1, description="Guardian/responsible person's full name.")
    

class StudentRegistration(BaseModel):
    student_id: UUID = Field(..., description="Student identifier.")
    full_name: str = Field(..., min_length=1, description="Student's full name.")
    grade_level: StudentGradeLevel = Field(..., description="Student's year/grade level selection.")
    email: EmailStr = Field(..., description="Student's email for login.")


class RegistrationPayload(BaseModel):
    model_config = ConfigDict(extra="forbid")

    responsible: ResponsibleRegistration
    student: StudentRegistration
