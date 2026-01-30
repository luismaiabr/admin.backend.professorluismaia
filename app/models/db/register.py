#let's create the register method using supabase client's register method
from app.models.db.supabase_client import SupabaseClient
#lets import the Lesson schema
from app.models.schemas.classes import Lesson


class RegisterModel:
    def __init__(self):
        self.client = SupabaseClient()
    #lets make register_class static
    @staticmethod
    def register(register_payload: Lesson):
        return SupabaseClient().register_class(register_payload) 