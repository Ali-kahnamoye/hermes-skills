# Force a list of executables onto the discrete GPU ("High performance").
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File set_gpu_preference.ps1
#        (edit $exes) or  ... -File set_gpu_preference.ps1 -Exes 'C:\a.exe','C:\b.exe'
param([string[]]$Exes = @())

$ErrorActionPreference = 'Stop'
$key = 'HKCU:\Software\Microsoft\DirectX\UserGpuPreferences'
if (-not (Test-Path $key)) { New-Item -Path $key -Force | Out-Null }

if (-not $Exes -or $Exes.Count -eq 0) {
    $Exes = @(
        'C:\Riot Games\League of Legends\Game\League of Legends.exe',
        'C:\Riot Games\League of Legends\LeagueClient.exe',
        'C:\Riot Games\League of Legends\LeagueClientUx.exe',
        'C:\Riot Games\Riot Client\RiotClientServices.exe',
        'C:\Program Files\obs-studio\bin\64bit\obs64.exe'
    )
}

foreach ($e in $Exes) {
    if (Test-Path -LiteralPath $e) {
        New-ItemProperty -Path $key -Name $e -Value 'GpuPreference=2;' -PropertyType String -Force | Out-Null
        Write-Output "SET    $e -> High performance"
    } else {
        Write-Output "SKIP   $e (not found)"
    }
}

Write-Output '--- verify ---'
(Get-ItemProperty -Path $key).PSObject.Properties |
    Where-Object { $_.Name -notlike 'PS*' } |
    ForEach-Object { '{0}  =  {1}' -f $_.Name, $_.Value }
