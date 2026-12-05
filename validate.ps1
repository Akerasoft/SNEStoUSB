# Copyright (c) Akerasoft 2026
param([string]$KiCadCli = 'kicad-cli', [switch]$FetchLufa)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$out = Join-Path $root ('validation/' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Path $out -Force | Out-Null
$results = @()
function Check([string]$Name, [scriptblock]$Action) {
    try { & $Action; $script:results += [pscustomobject]@{Check=$Name; Status='PASS'; Detail='Command completed'} }
    catch { $script:results += [pscustomobject]@{Check=$Name; Status='FAIL'; Detail=$_.Exception.Message} }
}
function Native([string]$Exe, [string[]]$ArgsList) {
    & $Exe @ArgsList
    if ($LASTEXITCODE -ne 0) { throw "$Exe exit code $LASTEXITCODE" }
}
Push-Location (Join-Path $root 'hardware')
try {
Check 'Schematic ERC' { Native $KiCadCli @('sch','erc','--exit-code-violations','-o',(Join-Path $out 'erc.rpt'),(Join-Path $root 'hardware/SNEStoUSB.kicad_sch')) }
Check 'PCB DRC' { Native $KiCadCli @('pcb','drc','--exit-code-violations','-o',(Join-Path $out 'drc.rpt'),(Join-Path $root 'hardware/SNEStoUSB.kicad_pcb')) }
} finally { Pop-Location }
Check 'Firmware build' { & (Join-Path $root 'firmware/build.ps1') -FetchLufa:$FetchLufa }
$results | Export-Csv -NoTypeInformation (Join-Path $out 'summary.csv')
$results | Format-Table -AutoSize
Write-Host "Reports: $out"
if ($results.Status -contains 'FAIL') { exit 1 }
