$ErrorActionPreference = 'Stop'
Push-Location (Split-Path $PSScriptRoot -Parent)
try {
    if (-not (Test-Path .venv/Scripts/python.exe)) {
        uv venv --python 3.12.11 .venv
        if ($LASTEXITCODE) { throw 'Could not create the Python environment' }
    }
    uv pip sync --python .venv/Scripts/python.exe --link-mode copy requirements-pythonopenscad.txt
    if ($LASTEXITCODE) { throw 'Could not install Python OpenSCAD dependencies' }
    & .venv/Scripts/python.exe scripts/verify-workzone.py
    if ($LASTEXITCODE) { throw 'Python OpenSCAD verification failed' }
} finally {
    Pop-Location
}
