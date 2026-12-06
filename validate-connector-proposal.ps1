# SNEStoUSB connector schematic candidate; review copy only.
param([string]$KiCadCli='kicad-cli')
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$source=Join-Path $root 'design-candidates/connector-v0.94'
$out=Join-Path $root ('validation/connector-review-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
Copy-Item -LiteralPath $source -Destination $out -Recurse
$files=@('SNEStoUSB.kicad_sch','SNEStoUSB.kicad_pro','sym-lib-table','fp-lib-table','Akerasoft_SNES.kicad_sym','Akerasoft_SNES.pretty/SNES_CONN.kicad_mod')
$hashes=[ordered]@{}
foreach($f in $files){
    $h=(Get-FileHash -LiteralPath (Join-Path $source $f) -Algorithm SHA256).Hash
    if((Get-FileHash -LiteralPath (Join-Path $out $f) -Algorithm SHA256).Hash -ne $h){throw "Review copy mismatch: $f"}
    $hashes[$f]=$h
}
$report=Join-Path $out 'connector-proposal-erc.rpt'
Push-Location $out
try {
    & $KiCadCli sch erc --exit-code-violations -o $report (Join-Path $out 'SNEStoUSB.kicad_sch')
    $ercExit=$LASTEXITCODE
} finally {Pop-Location}
$reportHash=$null
if(Test-Path -LiteralPath $report){$reportHash=(Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash}
[ordered]@{source_sha256=$hashes;erc_exit=$ercExit;report_sha256=$reportHash;note='Schematic review only; no PCB or fabrication approval'} | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 (Join-Path $out 'connector-proposal-capture.json')
Write-Host "Review files: $out"
if($ercExit -ne 0){throw 'Connector proposal ERC failed; upload report and capture'}
