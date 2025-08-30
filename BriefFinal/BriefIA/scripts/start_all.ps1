# scripts/start_all.ps1
$ErrorActionPreference = "Stop"

function Stop-PortListeners {
    param(
        [Parameter(Mandatory = $true)]
        [int[]]$Ports
    )

    foreach ($p in $Ports) {
        try {
            $conns = Get-NetTCPConnection -State Listen -LocalPort $p -ErrorAction Stop
            if ($conns) {
                foreach ($c in $conns) {
                    $procId = $c.OwningProcess
                    if ($procId -and ($procId -ne $PID)) {
                        try {
                            Write-Host "Arrêt du processus $procId sur le port $p..."
                            Stop-Process -Id $procId -Force -ErrorAction Stop
                        }
                        catch {
                            Write-Host "Échec Stop-Process, tentative taskkill /PID $procId..."
                            Start-Process -WindowStyle Hidden -FilePath "taskkill.exe" -ArgumentList "/PID $procId /F" -Wait
                        }
                    }
                }
                Write-Host "Port $p libéré."
            }
        }
        catch {
            Write-Host "Fallback netstat pour le port $p ..."
            $lines = netstat -ano | Select-String ":$p "
            foreach ($line in $lines) {
                $parts = ($line -replace '\s+', ' ').Trim().Split(' ')
                $procId = $parts[-1]
                if ($procId -match '^\d+$' -and ($procId -ne $PID)) {
                    try {
                        Write-Host "Arrêt du processus $procId sur le port $p (fallback)..."
                        Stop-Process -Id $procId -Force -ErrorAction Stop
                    }
                    catch {
                        Write-Host " Échec Stop-Process, tentative taskkill /PID $procId..."
                        Start-Process -WindowStyle Hidden -FilePath "taskkill.exe" -ArgumentList "/PID $procId /F" -Wait
                    }
                }
            }
            Write-Host "Port $p vérifié (fallback)."
        }
    }
}

# 1) Libération des ports
Stop-PortListeners -Ports @(8000, 5173)

# 2) Lancer backend
$backendScript = Join-Path $PSScriptRoot "dev_backend.ps1"
if (-not (Test-Path $backendScript)) {
    throw "Script backend introuvable : $backendScript"
}
$backend = Start-Process -PassThru powershell -ArgumentList "-NoExit -Command `"$backendScript`""

Start-Sleep -Seconds 2

# 3) Lancer frontend
$frontendScript = Join-Path $PSScriptRoot "dev_frontend.ps1"
if (-not (Test-Path $frontendScript)) {
    throw "Script frontend introuvable : $frontendScript"
}
$frontend = Start-Process -PassThru powershell -ArgumentList "-NoExit -Command `"$frontendScript`""

Write-Host "Backend PID: $($backend.Id) | Frontend PID: $($frontend.Id)"
Write-Host "Frontend: http://127.0.0.1:5173"
Write-Host "Backend : http://127.0.0.1:8000"
