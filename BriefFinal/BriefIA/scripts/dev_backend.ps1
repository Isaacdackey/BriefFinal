# scripts/dev_backend.ps1
$ErrorActionPreference = "Stop"

# 1) Aller à la racine du projet (le dossier qui contient "backend\" et "frontend\")
Set-Location "$PSScriptRoot\.."

# 2) Vérifier Python du venv
$venvPython = Join-Path "$PSScriptRoot\..\monvenv\Scripts" "python.exe"
if (-not (Test-Path $venvPython)) {
  throw "❌ monvenv introuvable. Chemin attendu : $venvPython"
}

# 3) Lancer Uvicorn en pointant le module complet (backend.app.main:app)
& $venvPython -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
