#lets create a router '/db/classes/get_classes_by_studentid' that uses the GetClassesService
#lets use ClassList schema from 'back.v0.professorluismaia\app\models\schemas\class.py'

from fastapi import APIRouter
from app.services.get_classes import GetClassesService
from app.models.schemas.classes import ClassList, LessonStatus

router = APIRouter()

@router.post("/db/classes/get_classes_by_studentid", response_model=ClassList)
async def get_classes_by_studentid(student_id: str, status: LessonStatus):
    return GetClassesService().get_classes_by_studentid(student_id, status)     