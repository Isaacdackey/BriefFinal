import React from "react";
import { getPresets, getSections } from "../api/client";
import type { BriefFormIn, BriefType, Tone, PresetsOut } from "../types/api";

export function BriefForm({
  onSubmit,
  loading,
  initialType
}: {
  onSubmit: (values: BriefFormIn) => void | Promise<void>;
  loading?: boolean;
  initialType: BriefType;
}) {
  const [presets, setPresets] = React.useState<PresetsOut | null>(null);
  const [sections, setSections] = React.useState<string[]>([]);
  const [type, setType] = React.useState<BriefType>(initialType);

  const [values, setValues] = React.useState<BriefFormIn>({
    type,
    companyName: "",
    sector: "",
    projectName: "",
    budgetK: 10,
    objective: "",
    targetAudience: "",
    creativeConstraints: "",
    distributionChannels: [],
    toneStyle: "professionnel",
    deliverables: [],
    sensitiveInfo: ""
  });

  React.useEffect(() => {
    getPresets()
      .then((p) => {
        setPresets(p);
        if (!values.sector && p.sectors?.length) {
          setValues((v) => ({ ...v, sector: p.sectors[0] }));
        }
      })
      .catch(console.error);
  }, []);

  React.useEffect(() => {
    setValues((v) => ({ ...v, type }));
    getSections(type)
      .then((s) => setSections(s))
      .catch(() => setSections([]));
  }, [type]);

  const update = <K extends keyof BriefFormIn>(k: K, val: BriefFormIn[K]) =>
    setValues((v) => ({ ...v, [k]: val }));

  const submit = (e: React.FormEvent) => {
    e.preventDefault();

    if ((values.deliverables?.length ?? 0) === 0) {
      alert("Sélectionne au moins un livrable.");
      return;
    }

    const payload: BriefFormIn = {
      ...values,
      type: values.type as "creatif" | "marketing" | "produit",
      toneStyle: values.toneStyle as "professionnel" | "fun" | "neutre" | "persuasif",
      budgetK: Number(values.budgetK ?? 0),
      creativeConstraints: values.creativeConstraints?.trim() ? values.creativeConstraints : null,
      sensitiveInfo: values.sensitiveInfo?.trim() ? values.sensitiveInfo : null,
      distributionChannels: Array.isArray(values.distributionChannels) ? values.distributionChannels : [],
      deliverables: Array.isArray(values.deliverables) ? values.deliverables : [],
    };

    onSubmit(payload);
  };

  const typeOptions =
    presets?.types?.map((t) => ({ value: t.type as BriefType, label: t.label })) ??
    [
      { value: "creatif" as const, label: "Brief Création" },
      { value: "marketing" as const, label: "Brief Marketing" },
      { value: "produit" as const, label: "Brief Produit" }
    ];

  const channels = presets?.channels ?? [];
  const deliverables = presets?.deliverables ?? [];
  const tones = (presets?.tones as Tone[]) ?? ["professionnel", "fun", "neutre", "persuasif"];

  return (
    <form className="space-y-4" onSubmit={submit}>
      <div className="grid sm:grid-cols-2 gap-4">
        <div>
          <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Type</label>
          <select
            className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
            value={type}
            onChange={(e) => setType(e.target.value as BriefType)}
          >
            {typeOptions.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Entreprise *</label>
          <input
            className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
            value={values.companyName}
            onChange={(e) => update("companyName", e.target.value)}
            required
            minLength={2}
            maxLength={120}
          />
        </div>

        <div>
          <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Secteur *</label>
          <select
            className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
            value={values.sector}
            onChange={(e) => update("sector", e.target.value)}
            required
          >
            {(presets?.sectors ?? ["Autre"]).map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Nom du projet *</label>
          <input
            className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
            value={values.projectName}
            onChange={(e) => update("projectName", e.target.value)}
            required
            minLength={2}
            maxLength={120}
          />
        </div>

        <div>
          <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Budget (K€) *</label>
          <input
            type="number"
            min={0}
            max={100000}
            className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
            value={values.budgetK}
            onChange={(e) => update("budgetK", Number(e.target.value))}
            required
          />
        </div>

        <div>
          <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Ton *</label>
          <select
            className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
            value={values.toneStyle}
            onChange={(e) => update("toneStyle", e.target.value as Tone)}
          >
            {tones.map((t) => (
              <option key={t} value={t}>
                {t}
              </option>
            ))}
          </select>
        </div>
      </div>

      <div>
        <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Objectif principal *</label>
        <textarea
          className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
          value={values.objective}
          onChange={(e) => update("objective", e.target.value)}
          required
          minLength={5}
          maxLength={800}
          rows={3}
        />
      </div>

      <div>
        <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Audience cible *</label>
        <textarea
          className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
          value={values.targetAudience}
          onChange={(e) => update("targetAudience", e.target.value)}
          required
          minLength={2}
          maxLength={500}
          rows={2}
        />
      </div>

      <div>
        <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Contraintes créatives (optionnel)</label>
        <textarea
          className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
          value={values.creativeConstraints ?? ""}
          onChange={(e) => update("creativeConstraints", e.target.value)}
          maxLength={600}
          rows={2}
        />
      </div>

      <div>
        <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Supports / Canaux *</label>
        <div className="mt-1 flex flex-wrap gap-3">
          {channels.map((c) => {
            const checked = values.distributionChannels.includes(c);
            return (
              <label key={c} className="inline-flex items-center gap-2 text-custom-white">
                <input
                  type="checkbox"
                  checked={checked}
                  onChange={(e) =>
                    update(
                      "distributionChannels",
                      e.target.checked
                        ? [...values.distributionChannels, c]
                        : values.distributionChannels.filter((x) => x !== c)
                    )
                  }
                  className="rounded focus:ring-emerald-500"
                />
                <span className="text-sm">{c}</span>
              </label>
            );
          })}
        </div>
      </div>

      <div>
        <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Livrables (au moins 1) *</label>
        <div className="mt-1 flex flex-wrap gap-3">
          {deliverables.map((d) => {
            const checked = values.deliverables.includes(d);
            return (
              <label key={d} className="inline-flex items-center gap-2 text-custom-white">
                <input
                  type="checkbox"
                  checked={checked}
                  onChange={(e) =>
                    update(
                      "deliverables",
                      e.target.checked
                        ? [...values.deliverables, d]
                        : values.deliverables.filter((x) => x !== d)
                    )
                  }
                  className="rounded focus:ring-emerald-500"
                />
                <span className="text-sm">{d}</span>
              </label>
            );
          })}
        </div>
      </div>

      <div>
        <label className="mb-1 block text-sm text-custom-white md:mb-2 md:text-base">Infos sensibles (optionnel)</label>
        <textarea
          className="mt-1 w-full rounded-lg bg-gray-700 px-3 py-2 text-sm text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 md:px-4 md:py-2 md:text-base"
          value={values.sensitiveInfo ?? ""}
          onChange={(e) => update("sensitiveInfo", e.target.value)}
          maxLength={1200}
          rows={2}
        />
      </div>

      {sections?.length > 0 && (
        <details className="rounded border border-emerald-600 p-3 text-custom-white">
          <summary className="cursor-pointer font-medium">
            Sections attendues ({sections.length})
          </summary>
          <ul className="list-disc pl-6 mt-2 text-sm">
            {sections.map((s) => (
              <li key={s}>{s}</li>
            ))}
          </ul>
        </details>
      )}

      <button
        type="submit"
        disabled={loading}
        className="flex w-full items-center justify-center space-x-2 rounded-lg bg-emerald-600 px-4 py-2 text-sm font-semibold text-white transition-colors duration-300 hover:bg-emerald-700 disabled:opacity-50 md:px-8 md:py-3 md:text-base"
      >
        <span>{loading ? "Génération..." : "Générer"}</span>
        <svg className="h-4 w-4 md:h-5 md:w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
        </svg>
      </button>
    </form>
  );
}