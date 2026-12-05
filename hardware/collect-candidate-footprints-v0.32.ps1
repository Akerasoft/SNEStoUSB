# Copyright (c) Akerasoft 2026
param([string]$KiCadRoot = "C:\Program Files\KiCad\10.0")
$ErrorActionPreference = 'Stop'
$lib = Join-Path $KiCadRoot 'share\kicad\footprints'
if (!(Test-Path $lib)) { throw "Footprint library not found: $lib" }
$out = Join-Path $PSScriptRoot '..\validation\candidate-footprints-v0.32'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$patterns = @('Crystal_SMD_5032-4Pin*.kicad_mod','*B3U*1000*.kicad_mod')
$rows = foreach ($pattern in $patterns) {
  $matches = @(Get-ChildItem -Path $lib -Recurse -File -Filter $pattern)
  if (!$matches.Count) { [pscustomobject]@{Pattern=$pattern;Path='NOT FOUND';SHA256=''} }
  foreach ($f in $matches) {
    Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $out $f.Name) -Force
    [pscustomobject]@{Pattern=$pattern;Path=$f.FullName;SHA256=(Get-FileHash $f.FullName -Algorithm SHA256).Hash}
  }
}
$rows | Export-Csv -NoTypeInformation -Path (Join-Path $out 'inventory.csv')
$zip = "$out.zip"
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
Write-Host "Upload: $zip"
