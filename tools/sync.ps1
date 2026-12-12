<#
.SYNOPSIS
    Refresh this archive from the live Hermes skills directory and rebuild the docs.

.EXAMPLE
    pwsh -File .\tools\sync.ps1
    $env:HERMES_SKILLS = 'D:\hermes\skills'; pwsh -File .\tools\sync.ps1
#>
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)

if ($env:HERMES_SKILLS) {
    $src = $env:HERMES_SKILLS
} elseif (Test-Path (Join-Path $env:LOCALAPPDATA 'hermes\skills')) {
    $src = Join-Path $env:LOCALAPPDATA 'hermes\skills'
} else {
    $src = Join-Path $HOME '.hermes\skills'
}
if (-not (Test-Path $src)) { throw "source skills directory not found: $src" }

$dest = Join-Path $here 'skills'
Write-Host "source: $src"
Write-Host "target: $dest"

Get-ChildItem -Force $dest -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force

foreach ($item in Get-ChildItem -Force $src) {
    if ($item.Name -eq '.hub') { continue }
    Copy-Item -Recurse -Force $item.FullName (Join-Path $dest $item.Name)
}

Get-ChildItem -Path $dest -Recurse -Directory -Filter '__pycache__' -ErrorAction SilentlyContinue |
    Remove-Item -Recurse -Force
Get-ChildItem -Path $dest -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -eq 'Thumbs.db' -or $_.Name -eq '.DS_Store' -or $_.Extension -eq '.pyc' } |
    Remove-Item -Force

$py = Get-Command python3 -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python -ErrorAction SilentlyContinue }
if (-not $py) { throw "python not found on PATH (needed to rebuild README.md and index.json)" }
& $py.Source (Join-Path $here 'tools\build_index.py') $here
Write-Host "done. review with 'git status' and commit."
