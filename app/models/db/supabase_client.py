import os
import requests
from uuid import UUID
from datetime import datetime, timezone
from dotenv import load_dotenv
#lets import RegisterPayload
from app.models.schemas.register_payload import RegistrationPayload
#lets import classes payload
from app.models.schemas.classes import Lesson

load_dotenv()

class SupabaseClient:
    """
    A client for interacting with Supabase using its REST API.
    """
    #lets create class variables SUPABASE_URL and SUPABASE_KEY using loadotenv
    SUPABASE_URL = os.getenv("PROJECT_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_SECRET_KEY")
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation"
    }


    def get_classes_by_studentid(self, student_id: UUID, status: str):
        """
        Retrieves classes for a specific student, filtered by status.
        Args:
            student_id: The UUID of the student.
            status: The status of the class (pending, confirmed, rejected, cancelled, completed).
        """
        params = {
            "student_id": f"eq.{str(student_id)}",
            "status": f"eq.{status}",
            "select": "id,student_id,teacher_id,subject,topic,date,start_time,end_time,timezone,status,notes,meeting_link,created_at,updated_at",
            "order": "date.desc,start_time.desc"
        }

        try:
            response = requests.get(
                f"{self.supabase_url}/rest/v1/classes",
                headers=self.headers,
                params=params
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error querying Supabase classes: {e}")
            return None
    #lets create a register class that uses the register_payload.py schema
    @staticmethod
    def register_class(register_payload: Lesson):
        """
        Registers a new class.
        Args:
            register_payload: The class data.
        """
        #lets update the 'try' to use static components
        try:
            url = f"{SupabaseClient.SUPABASE_URL}/rest/v1/classes"
            payload = register_payload.model_dump(mode='json')
            
            print(f"DEBUG: Registering class...")
            print(f"DEBUG: URL: {url}")
            print(f"DEBUG: Payload: {payload}")

            response = requests.post(
                url,
                headers=SupabaseClient.headers,
                json=payload
            )
            
            print(f"DEBUG: Response Status: {response.status_code}")
            print(f"DEBUG: Response Content: {response.text}")

            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error registering class: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"DEBUG: Error Response Body: {e.response.text}")
            return None 