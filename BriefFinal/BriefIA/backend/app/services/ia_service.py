# backend/app/services/ia_service.py
from __future__ import annotations
import uuid, time
import httpx
from typing import Dict, Any
from app.config.settings import settings
from app.schemas.brief_schema import BriefOut

class IAService:
    def __init__(self) -> None:
        self.provider = settings.PROVIDER.lower()
        self.timeout = settings.REQUEST_TIMEOUT
        self.retries = settings.RETRIES
        self.debug = settings.DEBUG_MODE

        # Endpoints par défaut si API_BASE_URL vide
        self.default_endpoints = {
            "openai":   "https://api.openai.com/v1/chat/completions",
            "deepseek": "https://api.deepseek.com/v1/chat/completions",
            "ollama":   "http://localhost:11434/api/generate",
        }
        self.base_url = settings.API_BASE_URL or self.default_endpoints[self.provider]

    # ----------- API publique utilisée par le router -----------
    def generate_from_prompt(self, brief_type: str, prompt: str, langue: str = "fr") -> BriefOut:
        start = time.perf_counter()

        if self.debug:
            md = self._mock_md(brief_type, prompt)
            return self._mk_out(brief_type, langue, md, start, tokens=0)

        # Appel réseau selon provider
        for attempt in range(self.retries + 1):
            try:
                md, tokens = self._call_llm(prompt)
                return self._mk_out(brief_type, langue, md, start, tokens=tokens)
            except Exception as e:
                if attempt >= self.retries:
                    raise
                # petit backoff linéaire
                time.sleep(0.5 * (attempt + 1))

    # ----------- Implémentation par provider -----------
    def _call_llm(self, prompt: str) -> tuple[str, int]:
        if self.provider == "openai":
            return self._call_openai(prompt)
        if self.provider == "deepseek":
            return self._call_deepseek(prompt)
        if self.provider == "ollama":
            return self._call_ollama(prompt)
        raise ValueError(f"Provider inconnu: {self.provider}")

    def _call_openai(self, prompt: str) -> tuple[str, int]:
        headers = {
            "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": settings.OPENAI_MODEL,
            "temperature": settings.TEMPERATURE,
            "max_tokens": settings.MAX_TOKENS,
            "messages": [
                {"role": "system", "content": "Tu es un expert qui rédige des briefs clairs en Markdown."},
                {"role": "user", "content": prompt},
            ],
        }
        with httpx.Client(timeout=self.timeout) as client:
            r = client.post(self.base_url, headers=headers, json=payload)
            r.raise_for_status()
            data = r.json()
        content = data["choices"][0]["message"]["content"]
        tokens = data.get("usage", {}).get("total_tokens", 0)
        return content, tokens

    def _call_deepseek(self, prompt: str) -> tuple[str, int]:
        headers = {
            "Authorization": f"Bearer {settings.DEEPSEEK_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": settings.DEEPSEEK_MODEL,
            "temperature": settings.TEMPERATURE,
            "max_tokens": settings.MAX_TOKENS,
            "messages": [
                {"role": "system", "content": "Tu es un expert qui rédige des briefs clairs en Markdown."},
                {"role": "user", "content": prompt},
            ],
        }
        with httpx.Client(timeout=self.timeout) as client:
            r = client.post(self.base_url, headers=headers, json=payload)
            r.raise_for_status()
            data = r.json()
        content = data["choices"][0]["message"]["content"]
        tokens = data.get("usage", {}).get("total_tokens", 0)
        return content, tokens

    def _call_ollama(self, prompt: str) -> tuple[str, int]:
        """
        Utilise l'API locale d'Ollama /api/generate (non-OpenAI).
        Prévois: `ollama run llama3.1:8b` ou autre modèle déjà pull.
        """
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,  # on veut une réponse unique pour simplifier
            "options": {
                "temperature": settings.TEMPERATURE,
            },
        }
        with httpx.Client(timeout=self.timeout) as client:
            r = client.post(self.base_url, json=payload)
            r.raise_for_status()
            data = r.json()
        # /api/generate renvoie "response": "..."; pas de tokens standard
        content = data.get("response", "")
        return content, 0

    # ----------- Helpers -----------
    def _mk_out(self, brief_type: str, langue: str, md: str, start: float, tokens: int) -> BriefOut:
        dur = int((time.perf_counter() - start) * 1000)
        return BriefOut(
            id="b_" + uuid.uuid4().hex[:10],
            type=brief_type,
            langue=langue,
            contenuMarkdown=md,
            meta={"durationMs": dur, "tokens": tokens},
        )

    def _mock_md(self, brief_type: str, prompt: str) -> str:
        return f"""# Brief {brief_type.capitalize()} (DEBUG)
Ce contenu est simulé pour le développement local.

## Prompt utilisé
{prompt[:800]}
"""
