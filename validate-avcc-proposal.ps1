# Copyright (c) Akerasoft 2026
param([string]$KiCadCli = 'kicad-cli')
$ErrorActionPreference = 'Stop'
$project = Join-Path $PSScriptRoot 'design-candidates/avcc-v0.91'
$out = Join-Path $PSScriptRoot ('validation/avcc-review-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $out -Force | Out-Null
$report = Join-Path $out 'avcc-proposal-erc.rpt'
$schematic = Join-Path $project 'SNEStoUSB_AVCC_PROPOSAL.kicad_sch'
$config = Join-Path $project 'SNEStoUSB_AVCC_PROPOSAL.kicad_pro'
foreach ($p in @($schematic,$config,(Join-Path $project 'sym-lib-table'),(Join-Path $project 'fp-lib-table'))) {
    if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { throw "Missing project file: $p" }
}
$manifest = [ordered]@{ schematic_sha256=(Get-FileHash -LiteralPath $schematic -Algorithm SHA256).Hash; project_sha256=(Get-FileHash -LiteralPath $config -Algorithm SHA256).Hash; symbol_table_sha256=(Get-FileHash -LiteralPath (Join-Path $project 'sym-lib-table') -Algorithm SHA256).Hash; footprint_table_sha256=(Get-FileHash -LiteralPath (Join-Path $project 'fp-lib-table') -Algorithm SHA256).Hash }
Push-Location $project
try {
    & $KiCadCli sch erc --exit-code-violations -o $report $schematic
    $ercExit = $LASTEXITCODE
} finally { Pop-Location }
$manifest['erc_exit'] = $ercExit
$manifest['report_sha256'] = if (Test-Path -LiteralPath $report) { (Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash } else { $null }
$manifest | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $out 'avcc-proposal-capture.json')
Write-Host "Reports: $out"
if ($ercExit -ne 0) { throw "Proposal ERC failed (exit $ercExit). Upload report and capture JSON." }
if (-not (Test-Path -LiteralPath $report)) { throw 'ERC report missing' }
$text = Get-Content -Raw -LiteralPath $report
if ($text -notmatch 'ERC messages:\s*0\s+Errors\s*0\s+Warnings\s*0' -or $text -notmatch '(?m)^\s*\*\* Ignored checks:\s*\r?\n\s*- None\s*$') { throw 'Strict proposal ERC gate failed: expected zero messages and no ignored checks. Upload report and capture JSON.' }
Write-Host 'Proposal ERC PASS (not fabrication approval)'
