# Copyright (c) Akerasoft 2026
param([string]$KiCadCli='kicad-cli',[string]$Python='python')
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$source=Join-Path $root 'design-candidates/avcc-v0.92'
$out=Join-Path $root ('validation/avcc-pcb-review-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
Copy-Item -LiteralPath $source -Destination $out -Recurse
$stem='SNEStoUSB_AVCC_PROPOSAL'
$board=Join-Path $out ($stem+'.kicad_pcb')
$sch=Join-Path $out ($stem+'.kicad_sch')
$sourceBoard=Join-Path $source ($stem+'.kicad_pcb')
$sourceHash=(Get-FileHash -LiteralPath $sourceBoard -Algorithm SHA256).Hash
if ((Get-FileHash -LiteralPath $board -Algorithm SHA256).Hash -ne $sourceHash) { throw 'Copy mismatch' }
$erc=Join-Path $out 'avcc-proposal-erc.rpt'
$drc=Join-Path $out 'avcc-filled-drc.rpt'
Push-Location $out
try {
    & $KiCadCli sch erc --exit-code-violations -o $erc $sch
    $ercExit=$LASTEXITCODE
    & $KiCadCli pcb drc --refill-zones --save-board --exit-code-violations -o $drc $board
    $drcExit=$LASTEXITCODE
} finally { Pop-Location }
$manifest=[ordered]@{source_board_sha256=$sourceHash;filled_board_sha256=(Get-FileHash -LiteralPath $board -Algorithm SHA256).Hash;source_schematic_sha256=(Get-FileHash -LiteralPath (Join-Path $source ($stem+'.kicad_sch')) -Algorithm SHA256).Hash;source_project_sha256=(Get-FileHash -LiteralPath (Join-Path $source ($stem+'.kicad_pro')) -Algorithm SHA256).Hash;source_rules_sha256=(Get-FileHash -LiteralPath (Join-Path $source ($stem+'.kicad_dru')) -Algorithm SHA256).Hash;erc_exit=$ercExit;drc_exit=$drcExit}
$manifest | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $out 'avcc-pcb-capture.json')
Write-Host "Review files: $out"
if ((Get-FileHash -LiteralPath $sourceBoard -Algorithm SHA256).Hash -ne $sourceHash) { throw 'Candidate source changed unexpectedly' }
if ($ercExit -ne 0 -or $drcExit -ne 0) { throw 'Candidate validation failed; upload reports, capture and board copy' }
& $Python (Join-Path $root 'tools/ground_fill_audit.py') $board --output (Join-Path $out 'ground-fill-audit.json')
if ($LASTEXITCODE -ne 0) { throw 'Ground audit failed; retain copy' }
& $Python (Join-Path $root 'tools/oscillator_ground_audit.py') $board --output (Join-Path $out 'oscillator-ground-audit.json')
if ($LASTEXITCODE -ne 0) { throw 'Oscillator audit failed; retain copy' }
Write-Host 'Review generated; inspect reports and compare ground coverage before acceptance.'
