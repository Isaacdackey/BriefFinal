# backend/app/utils/yaml_loader.py
from __future__ import annotations
from pathlib import Path
from typing import Any, Dict
import yaml

def load_yaml(relative_path: str) -> Dict[str, Any]:
    """
    Charge un fichier YAML situé dans backend/app/templates/.
    Exemple d'appel: load_yaml("prompts.yaml")
    """
    base = Path(__file__).resolve().parents[1] / "templates"
    path = base / relative_path
    if not path.exists():
        raise FileNotFoundError(f"YAML introuvable: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}
