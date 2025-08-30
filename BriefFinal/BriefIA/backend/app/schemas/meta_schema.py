# backend/app/schemas/meta_schema.py
from pydantic import BaseModel
from typing import List, Literal, Dict

BriefType = Literal["creatif","marketing","produit"]

class PresetsOut(BaseModel):
    types: List[Dict[str, str]]  # [{slug,label,type}]
    sectors: List[str]
    tones: List[str]
    channels: List[str]
    deliverables: List[str]
