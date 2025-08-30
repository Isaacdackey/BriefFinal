// Alignés sur backend/app/schemas/brief_schema.py et meta_schema.py

export type BriefType = "creatif" | "marketing" | "produit";
export type Tone = "professionnel" | "fun" | "neutre" | "persuasif";

export interface BriefFormIn {
  // contexte
  type: BriefType;
  companyName: string;
  sector: string;
  projectName: string;

  // budget
  budgetK: number; // 0..100000

  // objectifs & audience
  objective: string;        // 5..800
  targetAudience: string;   // 2..500

  // contraintes & supports
  creativeConstraints?: string|null;       // <=600
  distributionChannels: string[];     // from presets.channels

  // ton
  toneStyle: Tone;

  // livrables
  deliverables: string[];   // min 1

  // infos sensibles
  sensitiveInfo?: string|null;   // <=1200
}

export interface BriefOut {
  id: string;
  type: BriefType;
  langue: "fr" | "en";
  contenuMarkdown: string;
  meta: Record<string, number>;
}

export interface PresetTypeItem {
  slug: string;
  label: string;
  type: BriefType;
}

export interface PresetsOut {
  types: PresetTypeItem[]; // [{slug,label,type}]
  sectors: string[];
  tones: string[];
  channels: string[];
  deliverables: string[];
}
