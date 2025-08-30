# backend/app/schemas/brief_schema.py
from pydantic import BaseModel, Field, constr, conint, conlist, field_validator
from typing import Optional, List, Literal, Dict, Any

BriefType = Literal["creatif", "marketing", "produit"]
Tone = Literal["professionnel", "fun", "neutre", "persuasif"]

class BriefFormIn(BaseModel):
    # ... (tes champs inchangés)
    type: BriefType = Field(..., description="Type de brief")
    companyName: constr(strip_whitespace=True, min_length=2, max_length=120) = Field(...)
    sector: constr(strip_whitespace=True, min_length=2, max_length=80) = Field(...)
    projectName: constr(strip_whitespace=True, min_length=2, max_length=120) = Field(...)
    budgetK: conint(ge=0, le=100000) = Field(...)
    objective: constr(strip_whitespace=True, min_length=5, max_length=800) = Field(...)
    targetAudience: constr(strip_whitespace=True, min_length=2, max_length=500) = Field(...)

    # ⬇️ Champs optionnels: accepter None mais pas "" (on convertit "" → None)
    creativeConstraints: Optional[constr(strip_whitespace=True, min_length=2, max_length=600)] = None
    distributionChannels: conlist(str, min_length=0, max_length=20) = Field(default_factory=list)
    toneStyle: Tone = "professionnel"
    deliverables: conlist(str, min_length=1, max_length=20) = Field(...)
    sensitiveInfo: Optional[constr(strip_whitespace=True, min_length=2, max_length=1200)] = None

    @field_validator("creativeConstraints", "sensitiveInfo", mode="before")
    @classmethod
    def empty_string_to_none(cls, v: Any) -> Any:
        if v is None:
            return None
        if isinstance(v, str) and v.strip() == "":
            return None
        return v


class BriefOut(BaseModel):
    id: str
    type: BriefType
    langue: Literal["fr", "en"] = "fr"
    contenuMarkdown: str
    meta: Dict[str, int | float] = {}
