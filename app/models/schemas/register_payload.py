from enum import Enum
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID

class StudentGradeLevel(str, Enum):
    FUNDAMENTAL_1 = "Ensino Fundamental 1 (1º ao 5º ano)"
    FUNDAMENTAL_2 = "Ensino Fundamental 2 (6º ao 9º ano)"
    MEDIO = "Ensino Médio (1º ao 3º ano)"



class StudentRegistration(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    full_name: str = Field(..., min_length=1, description="Student's full name.", alias="nomeAluno")
    grade_level: StudentGradeLevel = Field(..., description="Student's year/grade level selection.", alias="anoSerie")
    email: EmailStr = Field(..., description="Student's email for login.", alias="emailAluno")


class StudentAccountRegistration(BaseModel):
    model_config = ConfigDict(extra="forbid")
    student: StudentRegistration
