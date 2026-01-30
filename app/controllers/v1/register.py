#lets create a register controller that uses 'back.v0.professorluismaia\app\schemas\register_payload.py'
from fastapi import APIRouter
#lets import the Lesson schema
from app.models.schemas.classes import Lesson   
#lets import register service
from app.services.register import RegisterService


router = APIRouter()

@router.post("/register")
async def register(payload: Lesson):
    return RegisterService.register(payload)    