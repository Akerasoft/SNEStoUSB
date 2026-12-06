# SNEStoUSB v0.95 - isolated connector candidate; never edit active hardware.
param([string]$KiCadCli='kicad-cli',[string]$Python='python')
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$source=Join-Path $root 'design-candidates/connector-v0.95'
$out=Join-Path $root ('validation/connector-pcb-review-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
Copy-Item -LiteralPath $source -Destination $out -Recurse
$hashes=[ordered]@{}
Get-ChildItem -LiteralPath $source -File -Recurse | ForEach-Object {
    $rel=$_.FullName.Substring($source.Length+1)
    $h=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
    if((Get-FileHash -LiteralPath (Join-Path $out $rel) -Algorithm SHA256).Hash -ne $h){throw "Copy mismatch: $rel"}
    $hashes[$rel]=$h
}
$board=Join-Path $out 'SNEStoUSB.kicad_pcb'
$sch=Join-Path $out 'SNEStoUSB.kicad_sch'
$erc=Join-Path $out 'connector-proposal-erc.rpt'
$drc=Join-Path $out 'connector-filled-drc.rpt'
Push-Location $out
try {
    & $KiCadCli sch erc --exit-code-violations -o $erc $sch
    $ercExit=$LASTEXITCODE
    & $KiCadCli pcb drc --refill-zones --save-board --exit-code-violations -o $drc $board
    $drcExit=$LASTEXITCODE
} finally {Pop-Location}
$reports=[ordered]@{}
foreach($report in @($erc,$drc)){
    if(Test-Path -LiteralPath $report){$reports[(Split-Path -Leaf $report)]=(Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash}
}
[ordered]@{source_sha256=$hashes;filled_board_sha256=(Get-FileHash -LiteralPath $board -Algorithm SHA256).Hash;erc_exit=$ercExit;drc_exit=$drcExit;report_sha256=$reports;note='Connector candidate only; no fabrication approval'} | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 (Join-Path $out 'connector-pcb-capture.json')
Write-Host "Review files: $out"
foreach($rel in $hashes.Keys){if((Get-FileHash -LiteralPath (Join-Path $source $rel) -Algorithm SHA256).Hash -ne $hashes[$rel]){throw "Source changed: $rel"}}
if($ercExit -ne 0 -or $drcExit -ne 0){throw 'Connector validation failed; upload available reports, manifest and PCB copy'}
foreach($tool in @('ground_fill_audit','oscillator_ground_audit','power_path_audit')){
    $name=$tool.Replace('_','-')+'.json'
    & $Python (Join-Path $root ('tools/'+$tool+'.py')) $board --output (Join-Path $out $name)
    if($LASTEXITCODE -ne 0){throw "Audit failed: $tool; upload available reports"}
}
Write-Host 'Review complete. Physical connector fit and continuity remain unverified.'
