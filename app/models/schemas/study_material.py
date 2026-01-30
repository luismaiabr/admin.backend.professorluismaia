from enum import Enum
from datetime import date
from pydantic import BaseModel, Field, HttpUrl, ConfigDict


class StudyMaterialType(str, Enum):
    article = "Artigo"
    video = "Videoaula"


class StudyMaterial(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(..., description="Unique study material identifier.")
    title: str = Field(..., min_length=1, description="Material title.")
    author: str = Field(..., min_length=1, description="Author of the material.")
    description: str = Field(..., min_length=1, description="Description of the material.")

    subject: str = Field(..., min_length=1, description="Subject/category, e.g., Mathematics, Physics, Chemistry, Biology, Geography, History, Portuguese, English.")
    topic: str = Field(..., min_length=1, description="Topic of the material.")
    material_type: StudyMaterialType = Field(..., description="Type of material (article or video).")

    published_date: date | None = Field(None, description="Display date shown in the UI.")
    url: HttpUrl | None = Field(None, description="Direct link to open the material.")
