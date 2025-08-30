// frontend/src/api/client.ts
import axios from "axios";
import type { BriefFormIn, BriefOut, BriefType, PresetsOut } from "../types/api";

function resolveBaseURL(): string {
  // 1) En prod (build), si VITE_API_BASE_URL est défini, on l’utilise
  const raw = import.meta.env.VITE_API_BASE_URL?.toString().trim();
  if (raw) return raw.replace(/\/$/, "");

  // 2) En dev (proxy Vite), on reste en relatif
  return "/";
}

export const api = axios.create({
  baseURL: resolveBaseURL(),
  timeout: 20000,
});

api.interceptors.response.use(
  (r) => r,
  (err) => {
    const data = err?.response?.data;
    const msg =
      data?.detail?.error?.message ||
      data?.detail ||
      err?.message ||
      "Erreur réseau. Vérifie le backend.";
    return Promise.reject(new Error(msg));
  }
);

// --- tes fonctions inchangées ---
export async function health(): Promise<{ status: string; provider: string; debug: boolean }> {
  const { data } = await api.get("/api/health");
  return data;
}

export async function getPresets(): Promise<PresetsOut> {
  const { data } = await api.get("/api/presets");
  return data;
}

export async function getSections(type: BriefType): Promise<string[]> {
  const { data } = await api.get(`/api/templates/${type}`);
  return data?.sections ?? [];
}

export async function generateBrief(payload: BriefFormIn): Promise<BriefOut> {
  const { data } = await api.post("/api/generate", payload);
  return data;
}
