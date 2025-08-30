# backend/app/routers/meta.py
from __future__ import annotations
from fastapi import APIRouter,HTTPException
from app.utils.yaml_loader import load_yaml

router = APIRouter(prefix="/api", tags=["Meta"])

@router.get("/presets")
def get_presets():
    """
    Sert tel quel le contenu de presets.yaml (types, sectors, tones, channels, deliverables).
    """
    return load_yaml("presets.yaml")

@router.get("/templates/{brief_type}")
def get_sections(brief_type: str):
    cfg = load_yaml("prompts.yaml")
    sections = cfg.get("sections", {}).get(brief_type)
    if not sections:  # <- si None ou vide, on lève une 404
        raise HTTPException(status_code=404, detail="Type de brief inconnu")
    return {"type": brief_type, "sections": sections}
