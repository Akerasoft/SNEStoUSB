# Copyright (c) Akerasoft 2026
param([string]$KiCadRoot = "C:\Program Files\KiCad\10.0")
$ErrorActionPreference = 'Stop'
$lib = Join-Path $KiCadRoot 'share\kicad\footprints'
if (!(Test-Path $lib)) { throw "Footprint library not found: $lib" }
$out = Join-Path $PSScriptRoot '..\validation\footprint-inventory-v0.24.csv'
$patterns = @('MountingHole_3.2mm_M3.kicad_mod','USB_C_Receptacle_GCT_USB4105*.kicad_mod','SOT-23-6.kicad_mod','TQFP-32_7x7mm_P0.8mm.kicad_mod')
$rows = foreach ($pattern in $patterns) {
  $matches = @(Get-ChildItem -Path $lib -Recurse -File -Filter $pattern)
  if (!$matches.Count) { [pscustomobject]@{Pattern=$pattern;Path='NOT FOUND';SHA256=''} }
  foreach ($f in $matches) { [pscustomobject]@{Pattern=$pattern;Path=$f.FullName;SHA256=(Get-FileHash $f.FullName -Algorithm SHA256).Hash} }
}
$rows | Export-Csv -Path $out -NoTypeInformation
$rows | Format-Table -AutoSize
Write-Host "Inventory: $out"
