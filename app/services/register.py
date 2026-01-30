#lets import register method from 'back.v0.professorluismaia\app\models\db\register.py'
from app.models.db.register import RegisterModel
#let's call the register method
#lets import the Lesson schema
from app.models.schemas.classes import Lesson


class RegisterService:
    def __init__(self):
        self.register_model = RegisterModel()
    #lets make register static
    @staticmethod
    def register(register_payload: Lesson):
        return RegisterModel.register(register_payload) 