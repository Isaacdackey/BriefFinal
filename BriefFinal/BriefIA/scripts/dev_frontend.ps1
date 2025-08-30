# scripts/dev_frontend.ps1
$ErrorActionPreference = "Stop"

# Aller dans le dossier frontend
Set-Location "$PSScriptRoot\..\frontend"

# Installer les deps si nécessaire
if (-not (Test-Path "node_modules")) {
  Write-Host "Installation des dépendances NPM (1ère fois)..."
  npm install
}

# IMPORTANT (Option B / proxy Vite) :
# Ne PAS définir VITE_API_BASE_URL ici. Le proxy Vite /api -> 127.0.0.1:8000 sera utilisé en dev.
npm run dev -- --host 127.0.0.1 --port 5173
