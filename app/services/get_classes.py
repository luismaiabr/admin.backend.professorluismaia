#lets import the client from 'back.v0.professorluismaia\app\models\db\supabase_client.py'

from app.models.db.supabase_client import SupabaseClient

class GetClassesService:
    def __init__(self):
        self.client = SupabaseClient()

    def get_classes_by_studentid(self, student_id: str, status: str):
        return self.client.get_classes_by_studentid(student_id, status) 