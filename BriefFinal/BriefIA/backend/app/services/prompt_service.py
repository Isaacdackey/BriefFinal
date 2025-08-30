# backend/app/services/prompt_service.py
from __future__ import annotations
from typing import List, Dict
from app.schemas.brief_schema import BriefFormIn
from app.utils.yaml_loader import load_yaml

class PromptService:
    """
    Construit le prompt à partir:
      - prompts.yaml: sections attendues + énoncés (base/ton/longueur)
      - presets.yaml: listes de choix UI (tones/channels/deliverables/sectors...)
    Aucun libellé en dur dans le code, tout vient des YAML.
    """

    def __init__(self) -> None:
        self.prompts_cfg = load_yaml("prompts.yaml")
        self.presets_cfg = load_yaml("presets.yaml")

        # Caches dérivés
        self._sections = self.prompts_cfg.get("sections", {})
        self._prompts  = self.prompts_cfg.get("prompts", {})
        self._tones: List[str] = self.presets_cfg.get("tones", [])
        self._channels: List[str] = self.presets_cfg.get("channels", [])
        self._deliverables: List[str] = self.presets_cfg.get("deliverables", [])
        self._sectors: List[str] = self.presets_cfg.get("sectors", [])

    # ---------- Expositions utiles pour l’API ----------
    def sections_for_type(self, brief_type: str) -> List[str]:
        """
        Renvoie la liste de sections attendues pour un type (via prompts.yaml -> sections).
        """
        return list(self._sections.get(brief_type, []))

    def allowed_tones(self) -> List[str]:
        return list(self._tones)

    def allowed_channels(self) -> List[str]:
        return list(self._channels)

    def allowed_deliverables(self) -> List[str]:
        return list(self._deliverables)

    def allowed_sectors(self) -> List[str]:
        return list(self._sectors)

    # ---------- Construction du prompt IA ----------
    def build_prompt_from_form(self, f: BriefFormIn) -> str:
        """
        Valide les entrées par rapport aux presets YAML (quand pertinent),
        puis construit le prompt final en combinant base + ton + longueur + champs du formulaire.
        """
        # 1) Validations "métier" cohérentes avec presets.yaml
        self._validate_against_presets(f)

        # 2) Récupération des morceaux depuis prompts.yaml
        p = self._prompts.get(f.type)
        if not p:
            raise ValueError(f"Type de brief inconnu dans prompts.yaml: {f.type}")

        base = p.get("base")
        tone_map: Dict[str, str] = p.get("ton", {})
        length_map: Dict[str, str] = p.get("longueur", {})

        tone_txt = tone_map.get(f.toneStyle)
        if not tone_txt:
            # Fallback explicite si le ton n'est pas défini dans prompts.yaml
            raise ValueError(f"Ton '{f.toneStyle}' non défini pour le type '{f.type}' dans prompts.yaml")

        # On mappe le slider "longueur" du formulaire sur les clés du YAML
        # Choix: "court"|"moyen"|"long" – passe par BriefFormIn ? (ici, on le déduit via budgetK ou laisse "moyen")
        # -> Comme ton form n'a pas de champ longueur explicite, on choisit "moyen" par défaut.
        length_txt = length_map.get("moyen") or ""

        # 3) Assemblage des champs du formulaire
        sections = self.sections_for_type(f.type)
        livrables = ", ".join(f.deliverables)
        channels = ", ".join(f.distributionChannels) if f.distributionChannels else "—"

        # 4) Prompt final (en Markdown)
        parts = [
            base.strip(),
            tone_txt.strip(),
            length_txt.strip(),
            "",
            f"Type de brief: **{f.type}**.",
            f"Entreprise: **{f.companyName}**. Projet: **{f.projectName}**.",
            f"Secteur: **{f.sector}**. Budget (approx.): **{f.budgetK} K€**.",
            f"Objectif principal: {f.objective}",
            f"Audience cible: {f.targetAudience}",
            f"Ton & style souhaités: {f.toneStyle}",
            f"Supports/Canaux: {channels}",
            f"Livrables attendus: {livrables}",
        ]

        if f.creativeConstraints:
            parts.append(f"Contraintes créatives: {f.creativeConstraints}")
        if f.sensitiveInfo:
            parts.append("**Informations sensibles (à traiter avec discrétion):** " + f.sensitiveInfo)

        if sections:
            parts.append(
                "Structure attendue (utiliser ces titres si pertinent): "
                + ", ".join(sections)
            )

        parts += [
            "",
            "Règles de rédaction:",
            "- Sois clair, concis et orienté résultats.",
            "- Utilise des titres et des listes à puces.",
            "- Évite le jargon inutile.",
            "Langue de sortie: Français.",
        ]

        return "\n".join([s for s in parts if s]).strip()

    # ---------- Aides ----------
    def _validate_against_presets(self, f: BriefFormIn) -> None:
        """
        Valide certains champs utilisateur contre presets.yaml.
        On ne bloque pas sur le secteur si 'Autre' est toléré par la liste.
        """
        # ton
        if self._tones and f.toneStyle not in self._tones:
            raise ValueError(f"Ton non autorisé: {f.toneStyle}. Valeurs possibles: {', '.join(self._tones)}")

        # channels (si fournis)
        if f.distributionChannels:
            unknown = [c for c in f.distributionChannels if c not in self._channels]
            if unknown:
                raise ValueError(f"Supports de diffusion inconnus: {', '.join(unknown)}")

        # deliverables
        unknown_deliv = [d for d in f.deliverables if d not in self._deliverables]
        if unknown_deliv:
            raise ValueError(f"Livrables inconnus: {', '.join(unknown_deliv)}")

        # sector (optionnel: autorise 'Autre')
        if self._sectors and f.sector not in self._sectors:
            # Si 'Autre' existe dans la liste, on tolère n'importe quelle valeur utilisateur.
            if "Autre" not in self._sectors:
                raise ValueError(f"Secteur non listé: {f.sector}. Valeurs possibles: {', '.join(self._sectors)}")
