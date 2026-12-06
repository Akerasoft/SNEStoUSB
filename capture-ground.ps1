# Copyright (c) Akerasoft 2026
# Capture a filled review copy, never save over the active design.
param([string]$KiCadCli='kicad-cli', [string]$Python='python')
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$out=Join-Path $root ('validation/ground-review-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $out | Out-Null
$source=Join-Path $root 'hardware/SNEStoUSB.kicad_pcb'
$sourceHash=(Get-FileHash -Algorithm SHA256 $source).Hash
$copyDir=Join-Path $out 'hardware'
Copy-Item -LiteralPath (Join-Path $root 'hardware') -Destination $copyDir -Recurse
$board=Join-Path $copyDir 'SNEStoUSB.kicad_pcb'
if ((Get-FileHash -Algorithm SHA256 $board).Hash -ne $sourceHash) { throw 'Review copy differs from active PCB' }
Write-Host "Review copy: $board"
$report=Join-Path $out 'filled-drc.rpt'
Push-Location $copyDir
try {
    & $KiCadCli pcb drc --schematic-parity --refill-zones --save-board --exit-code-violations -o $report $board
    $drcExit=$LASTEXITCODE
} finally { Pop-Location }
if ((Get-FileHash -Algorithm SHA256 $source).Hash -ne $sourceHash) { throw 'Active PCB unexpectedly changed' }
if (-not (Test-Path -LiteralPath $report)) { throw 'Missing filled DRC report' }
$manifest=[ordered]@{source_board_sha256=$sourceHash;filled_board_sha256=(Get-FileHash -Algorithm SHA256 $board).Hash;source_project_sha256=(Get-FileHash -Algorithm SHA256 (Join-Path $root 'hardware/SNEStoUSB.kicad_pro')).Hash;source_rules_sha256=(Get-FileHash -Algorithm SHA256 (Join-Path $root 'hardware/SNEStoUSB.kicad_dru')).Hash;drc_exit=$drcExit;note='Review copy only; no fabrication approval'}
$manifest | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $out 'ground-capture.json')
if ($drcExit -ne 0) { throw "KiCad DRC/save failed (exit $drcExit). Review copy retained at $board. Upload report, capture manifest and review PCB." }
foreach($tool in @('ground_fill_audit','oscillator_ground_audit','combined_power_audit')) {
    & $Python (Join-Path $root ('tools/'+$tool+'.py')) $board --output (Join-Path $out ($tool.Replace('_','-')+'.json'))
    if ($LASTEXITCODE -ne 0) { throw "Audit failed: $tool; review copy retained at $board" }
}
Write-Host "Ground review evidence: $out"
