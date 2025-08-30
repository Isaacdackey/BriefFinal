# backend/app/routers/generation.py
from __future__ import annotations
from fastapi import APIRouter, HTTPException
from app.schemas.brief_schema import BriefFormIn, BriefOut
from app.services.prompt_service import PromptService
from app.services.ia_service import IAService

router = APIRouter(prefix="/api", tags=["Generation"])

prompt_service = PromptService()
ia_service = IAService()

@router.post("/generate", response_model=BriefOut)
def generate(form: BriefFormIn) -> BriefOut:
    try:
        prompt = prompt_service.build_prompt_from_form(form)
        return ia_service.generate_from_prompt(form.type, prompt, langue="fr")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
