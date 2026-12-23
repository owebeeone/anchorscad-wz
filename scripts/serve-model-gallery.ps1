param([int]$Port = 8765, [ValidateSet('gallery','direct-gallery')][string]$Gallery = 'gallery')
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$site = Join-Path $root "artifacts/$Gallery"
$python = Join-Path $root '.venv/Scripts/python.exe'
foreach ($file in 'index.html','status.json') {
    if (!(Test-Path -LiteralPath (Join-Path $site $file))) { throw "Gallery is missing $file" }
}
$url = "http://127.0.0.1:$Port/"
try { $response = Invoke-WebRequest -Uri $url -TimeoutSec 2 -UseBasicParsing } catch { $response = $null }
if (!$response) {
    $process = Start-Process -FilePath $python -WindowStyle Hidden -WorkingDirectory $site -PassThru `
        -ArgumentList '-I','-B','-m','http.server',$Port,'--bind','127.0.0.1' `
        -RedirectStandardError (Join-Path $root "artifacts/gallery-$Port.log")
    Start-Sleep -Seconds 1
    if ($process.HasExited) { throw "Gallery server could not start on port $Port" }
    $response = Invoke-WebRequest -Uri $url -TimeoutSec 5 -UseBasicParsing
    Write-Output "Server process $($process.Id)"
}
if ($response.Content -notmatch 'AnchorSCAD Browser') { throw "Another site uses port $Port" }
Write-Output $url
